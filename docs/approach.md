# Technical Approach

This document outlines the technical implementation strategies for programmatic flight search, focusing on Selenium-based web scraping and Apify integration.

## Architecture Overview

The flight search system consists of several key components:

1. **Search Interface**: Translates search parameters into appropriate queries
2. **Data Extraction Layer**: Retrieves data from Google Flights
3. **Parsing Engine**: Converts HTML/DOM into structured data
4. **Storage Layer**: Persists results for analysis
5. **Error Handling**: Manages failures, retries, and edge cases

## Selenium-Based Approach

### Why Selenium?

Selenium is designed for browser automation and testing, but can be adapted for web scraping:

- **JavaScript execution**: Google Flights is a Single Page Application (SPA) requiring full JavaScript rendering
- **Dynamic content**: Flight results load asynchronously after user interactions
- **User simulation**: Selenium can mimic human behavior to avoid detection
- **Cross-browser support**: Works with Chrome, Firefox, Safari, and Edge

### Architecture Components

#### 1. WebDriver Configuration

```
Browser Options:
- Headless mode (optional): Run without visible UI
- User agent: Identify as legitimate browser
- Window size: Standard desktop viewport
- Disable automation flags: Remove WebDriver detection signals
- Proxy configuration: Rotate IPs if needed
```

**Anti-detection considerations**:
- WebDriver exposes `navigator.webdriver` property
- Timing patterns differ from human interaction
- Missing browser plugins and fonts
- Canvas fingerprinting differences
- WebGL and audio context inconsistencies

#### 2. Search Flow

**Step 1: Navigate to Google Flights**
```
Base URL: https://www.google.com/travel/flights
Query parameters: Origin, destination, dates, passenger count, cabin class
```

**Step 2: Wait for Page Load**
```
Strategies:
- Explicit waits: Wait for specific elements (e.g., flight cards)
- Implicit waits: Global timeout for element location
- Custom conditions: Check for loading spinners to disappear
```

**Step 3: Handle Dynamic Loading**
```
Challenges:
- Infinite scroll for additional results
- "Show more" buttons for expanded details
- Lazy loading of images and secondary data
- Real-time price updates
```

**Step 4: Extract Data**
```
Target elements:
- Flight cards: Container for each option
- Airline and flight numbers
- Departure/arrival times and airports
- Duration and stop information
- Price elements
- Booking links
```

**Step 5: Pagination and Sorting**
```
Interactions:
- Sort dropdown (price, duration, departures)
- Filter panels (stops, airlines, times)
- "Best flights" vs "Other flights" sections
- Date grid for price comparison
```

### Implementation Considerations

#### Timing and Waits

Google Flights loads data in multiple phases:
1. Initial page skeleton (< 1 second)
2. Primary flight results (2-5 seconds)
3. Additional options and alternatives (5-10 seconds)
4. Price history and predictions (10-15 seconds)

**Best practice**: Use explicit waits for specific elements rather than fixed time delays.

#### Element Selection Strategy

**Priority order**:
1. Data attributes (`data-*`): Most stable, semantically meaningful
2. IDs: Unique but may change with updates
3. Classes: Frequently updated for styling
4. XPath/CSS with text content: Most fragile

**Example selectors** (illustrative, subject to change):
- Flight cards: `div[jsname][data-price]` or `.result-item`
- Price: `span.price-text` or `[data-gs-price]`
- Duration: `div[aria-label*="Total duration"]`

#### State Management

Maintain context across searches:
- Session cookies for consistency
- Browser fingerprint stability
- Search history and preferences
- Timezone and locale settings

### Selenium Limitations

**Performance**:
- 5-15 seconds per search (vs. < 1 second for APIs)
- Memory intensive (200-500 MB per browser instance)
- CPU overhead for rendering

**Reliability**:
- UI changes break selectors
- Random timeouts and loading failures
- CAPTCHA challenges
- IP rate limiting and blocking

**Scalability**:
- Difficult to parallelize (resource constraints)
- Not suitable for high-volume applications
- Requires proxy rotation for distributed searches

## Apify-Based Approach

### What is Apify?

Apify is a cloud platform for web scraping and automation:
- Pre-built "Actors" for common scraping tasks
- Managed browser pool and proxy infrastructure
- API-based execution and result retrieval
- Scheduling and monitoring tools

### Google Flights Actor

Apify provides a Google Flights scraper actor that handles:
- Browser automation and rendering
- Anti-bot evasion techniques
- Result parsing and structuring
- Pagination and data collection

### Integration Architecture

#### 1. Actor Configuration

```
Input parameters:
- Origin airport (IATA code)
- Destination airport (IATA code)
- Departure date (YYYY-MM-DD)
- Return date (optional, for round trips)
- Passenger count and cabin class
- Currency preference
```

#### 2. Execution Flow

**Step 1: Submit Actor Run**
```
Method: POST to Apify API
Endpoint: /v2/acts/{actorId}/runs
Authentication: API token in header
Payload: Search parameters as JSON
```

**Step 2: Poll for Completion**
```
States:
- READY: Queued for execution
- RUNNING: Currently scraping
- SUCCEEDED: Completed successfully
- FAILED: Error occurred
- TIMED-OUT: Exceeded time limit
```

**Step 3: Retrieve Results**
```
Method: GET dataset items
Format: JSON array of flight objects
Pagination: Handle large result sets
```

#### 3. Data Processing

Apify returns structured JSON:
```
{
  "flights": [
    {
      "id": "unique_identifier",
      "airline": "Airline Name",
      "flightNumber": "AA123",
      "departure": {
        "airport": "JFK",
        "time": "2024-03-15T08:30:00",
        "terminal": "4"
      },
      "arrival": {
        "airport": "LAX",
        "time": "2024-03-15T11:45:00",
        "terminal": "1"
      },
      "duration": 375,
      "stops": 0,
      "price": {
        "amount": 245.00,
        "currency": "USD"
      }
    }
  ]
}
```

### Apify Advantages

**Abstraction**:
- No browser management
- No selector maintenance
- Automatic retry logic
- Built-in error handling

**Infrastructure**:
- Cloud-based execution
- Proxy rotation included
- Parallel execution supported
- Persistent storage

**Reliability**:
- Maintained by Apify team
- Adapts to website changes
- Monitoring and alerts
- SLA for uptime

### Apify Limitations

**Cost**:
- Per-run pricing model
- Compute time charges
- Data transfer fees
- No free tier for production

**Control**:
- Limited customization
- Black-box implementation
- Dependent on Apify updates
- Rate limits imposed by platform

**Legal**:
- Still violates Google ToS
- Apify provides the tool, user assumes liability
- Terms explicitly state user responsibility for compliance

## Hybrid Approach

For production systems requiring flight data:

1. **Primary**: Use official APIs (Amadeus, Skyscanner, etc.)
2. **Fallback**: Apify for routes not covered by APIs
3. **Research**: Selenium for understanding data structures and prototyping
4. **Caching**: Aggressive caching to minimize requests
5. **Monitoring**: Track success rates and adjust strategies

## Rate Limiting and Politeness

Regardless of approach, implement responsible scraping:

**Rate limiting**:
- Minimum 3-5 seconds between requests
- Randomize intervals (jitter)
- Respect HTTP 429 (Too Many Requests) responses
- Exponential backoff on failures

**Identification**:
- Accurate User-Agent headers
- Contact information in requests (when possible)
- Document purpose and scope

**Resource consideration**:
- Cache results for identical queries
- Avoid duplicate searches
- Limit concurrent connections
- Schedule during off-peak hours

## Monitoring and Observability

Track key metrics:

**Success rates**:
- Searches completed vs. failed
- CAPTCHA encounter frequency
- Timeout occurrences

**Performance**:
- Average search duration
- Data completeness
- Result count variations

**Cost**:
- Apify compute usage
- Proxy service costs
- Infrastructure expenses

**Quality**:
- Price accuracy (spot check against manual searches)
- Data freshness
- Missing fields frequency

## Next Steps

Before implementation:
1. Review data model requirements (see `data-model.md`)
2. Understand limitations and constraints (see `limitations.md`)
3. Set up development environment (see `getting-started.md`)
4. Decide on primary approach based on use case
5. Implement with comprehensive error handling and logging

## Recommendations

**For learning and research**:
- Start with Selenium for full control and understanding
- Limit to personal use, low volume
- Focus on understanding data structures

**For prototype or low-volume applications**:
- Consider Apify for faster development
- Implement proper rate limiting
- Plan migration path to APIs

**For production systems**:
- Use official APIs despite limitations
- Combine multiple API sources
- Maintain legal compliance
- Budget for API costs as operational expense

## References

- Selenium WebDriver documentation
- Apify platform documentation
- Google Flights URL structure analysis
- Web scraping best practices and ethics
