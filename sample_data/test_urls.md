# Sample Wikipedia URLs for Testing

## Recommended Test URLs

1. **https://en.wikipedia.org/wiki/Alan_Turing**
   - Expected: Historical figure, computer science, good for testing biography-based questions
   - Difficulty: Mixed (easy to hard)
   - Related topics: Computer science, cryptography, artificial intelligence

2. **https://en.wikipedia.org/wiki/World_War_II**
   - Expected: Major historical event, many facts and dates
   - Difficulty: Wide range (dates easy, complex causes hard)
   - Related topics: Military history, 20th century events

3. **https://en.wikipedia.org/wiki/Artificial_intelligence**
   - Expected: Technical concept, good for science/tech questions
   - Difficulty: Medium to hard (technical concepts)
   - Related topics: Computer science, machine learning, robotics

4. **https://en.wikipedia.org/wiki/Marie_Curie**
   - Expected: Historical scientist, good biographical questions
   - Difficulty: Easy to medium
   - Related topics: Physics, chemistry, Nobel Prize

5. **https://en.wikipedia.org/wiki/Climate_change**
   - Expected: Environmental topic, current events relevance
   - Difficulty: Medium to hard (complex concepts)
   - Related topics: Environment, science, policy

## Test Scenarios

### Basic Functionality Test
1. Generate quiz for Alan Turing
2. Verify quiz has 8 questions
3. Check that all questions have 4 options
4. Verify difficulty distribution (3 easy, 3 medium, 2 hard)
5. Test "Take Quiz" functionality
6. Check history tab for saved quiz

### Error Handling Test
1. Invalid URL (should show validation error)
2. Non-Wikipedia URL (should reject)
3. Network timeout (should handle gracefully)

### UI/UX Test
1. Test URL validation and preview
2. Test pagination in history
3. Test search functionality
4. Test modal interactions
5. Test responsive design on mobile

### Performance Test
1. Multiple quiz generations in sequence
2. Large quiz histories (pagination)
3. Search performance with many records