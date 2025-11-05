"""
Wikipedia scraping service using BeautifulSoup
"""

import requests
from bs4 import BeautifulSoup
import re
import time
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse, urljoin
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WikipediaScraper:
    """Service for scraping Wikipedia articles and extracting content"""
    
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'QuizGenerator/1.0 (Educational Project; Contact: admin@example.com)'
        })
    
    def is_valid_wikipedia_url(self, url: str) -> bool:
        """Check if the URL is a valid Wikipedia article URL"""
        try:
            parsed = urlparse(url)
            return (parsed.netloc.lower() in ['en.wikipedia.org', 'wikipedia.org'] and 
                   '/wiki/' in parsed.path and 
                   not any(exclude in parsed.path.lower() for exclude in 
                          ['file:', 'category:', 'template:', 'list:', 'portal:']))
        except Exception:
            return False
    
    def extract_article_title(self, url: str) -> Optional[str]:
        """Extract article title from Wikipedia URL"""
        try:
            # Extract title from URL path
            path_parts = urlparse(url).path.split('/')
            if 'wiki' in path_parts:
                wiki_index = path_parts.index('wiki')
                if wiki_index + 1 < len(path_parts):
                    title = path_parts[wiki_index + 1].replace('_', ' ')
                    return title
        except Exception as e:
            logger.error(f"Error extracting title from URL {url}: {e}")
        return None
    
    def scrape_article(self, url: str) -> Dict:
        """Scrape Wikipedia article and extract structured content"""
        try:
            logger.info(f"Scraping article: {url}")
            
            # Validate URL
            if not self.is_valid_wikipedia_url(url):
                raise ValueError("Invalid Wikipedia article URL")
            
            # Make request with timeout
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            
            # Parse HTML
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Remove unwanted elements
            for element in soup.find_all(['script', 'style', 'nav', 'footer', 'aside']):
                element.decompose()
            
            # Extract main content
            content_div = soup.find('div', {'id': 'mw-content-text'})
            if not content_div:
                raise ValueError("Could not find main content area")
            
            # Extract title
            title = self.extract_article_title(url)
            if not title:
                title_elem = soup.find('h1', {'id': 'firstHeading'})
                title = title_elem.text.strip() if title_elem else "Unknown"
            
            # Extract summary (first few paragraphs)
            summary = self._extract_summary(content_div)
            
            # Extract sections
            sections = self._extract_sections(content_div)
            
            # Extract key entities (people, organizations, locations)
            key_entities = self._extract_key_entities(content_div, summary)
            
            # Get raw HTML for reference
            raw_html = str(content_div)[:10000]  # Limit size
            
            result = {
                'title': title,
                'summary': summary,
                'sections': sections,
                'key_entities': key_entities,
                'raw_html': raw_html,
                'url': url
            }
            
            logger.info(f"Successfully scraped article: {title}")
            return result
            
        except requests.RequestException as e:
            logger.error(f"Network error scraping {url}: {e}")
            raise Exception(f"Failed to fetch article: {str(e)}")
        except Exception as e:
            logger.error(f"Error scraping {url}: {e}")
            raise Exception(f"Failed to process article: {str(e)}")
    
    def _extract_summary(self, content_div: BeautifulSoup) -> str:
        """Extract summary from first few paragraphs"""
        try:
            paragraphs = content_div.find_all('p')
            summary_parts = []
            
            for p in paragraphs[:3]:  # Get first 3 paragraphs
                text = p.get_text().strip()
                if text and len(text) > 50:  # Only include substantial paragraphs
                    summary_parts.append(text)
            
            summary = ' '.join(summary_parts)
            
            # Clean up summary
            summary = re.sub(r'\[\d+\]', '', summary)  # Remove citation numbers
            summary = re.sub(r'\s+', ' ', summary).strip()  # Normalize whitespace
            
            return summary[:1000]  # Limit summary length
        except Exception as e:
            logger.error(f"Error extracting summary: {e}")
            return ""
    
    def _extract_sections(self, content_div: BeautifulSoup) -> List[str]:
        """Extract major sections from the article"""
        try:
            sections = []
            # Find all section headers
            headers = content_div.find_all(['h1', 'h2', 'h3'])
            
            for header in headers:
                # Skip references and external links sections
                header_text = header.get_text().strip().lower()
                if any(exclude in header_text for exclude in ['references', 'external links', 'see also']):
                    continue
                    
                # Get header text without numbering
                text = re.sub(r'^\d+\.?\s*', '', header.get_text().strip())
                if text and len(text) > 3:
                    sections.append(text)
            
            return sections[:10]  # Limit to first 10 sections
        except Exception as e:
            logger.error(f"Error extracting sections: {e}")
            return []
    
    def _extract_key_entities(self, content_div: BeautifulSoup, summary: str) -> Dict:
        """Extract key entities (people, organizations, locations)"""
        try:
            # Combine summary with first section for entity extraction
            text_for_entities = summary + " " + " ".join([
                p.get_text()[:500] for p in content_div.find_all('p')[:2]
            ])
            
            # Simple entity extraction using capitalization patterns
            entities = {
                'people': [],
                'organizations': [],
                'locations': []
            }
            
            # Extract capitalized words and phrases
            # This is a simplified approach - in production, you'd use NER
            patterns = {
                'people': r'\b[A-Z][a-z]+ [A-Z][a-z]+\b',  # Two-word names
                'organizations': r'\b(University|College|Institute|Corporation|Company|Bank|Museum|Academy)\b',
                'locations': r'\b[A-Z][a-z]+, [A-Z][a-z]+\b|\b[A-Z][a-z]+ (State|Country|City|Province|County)\b'
            }
            
            for entity_type, pattern in patterns.items():
                matches = re.findall(pattern, text_for_entities)
                entities[entity_type] = list(set(matches))[:5]  # Limit and deduplicate
            
            return entities
        except Exception as e:
            logger.error(f"Error extracting entities: {e}")
            return {'people': [], 'organizations': [], 'locations': []}

# Test the scraper
if __name__ == "__main__":
    scraper = WikipediaScraper()
    
    # Test with a sample URL
    test_url = "https://en.wikipedia.org/wiki/Alan_Turing"
    try:
        result = scraper.scrape_article(test_url)
        print("Scraping successful!")
        print(f"Title: {result['title']}")
        print(f"Summary: {result['summary'][:200]}...")
        print(f"Sections: {result['sections'][:3]}")
    except Exception as e:
        print(f"Scraping failed: {e}")