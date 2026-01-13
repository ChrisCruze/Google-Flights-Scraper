# Limitations and Constraints

This document outlines the known limitations, constraints, edge cases, and failure modes of programmatic flight search approaches. Understanding these limitations is critical for building robust systems and setting appropriate expectations.

## Legal and Terms of Service Limitations

### Fundamental Constraint

**Google Flights prohibits automated access.**

This is the most significant limitation and cannot be technically overcome:
- Violating ToS can result in IP bans, legal action, or service denial
- No amount of technical sophistication makes scraping compliant
- Risk exists regardless of implementation quality

### Implications

**Cannot be used for**:
- Commercial products selling flight search services
- High-volume production applications
- Services competing with Google's offerings
- Any use that could be considered unfair competition

**Acceptable use cases** (grey area, still technically violating ToS):
- Personal research and learning
- Academic studies with limited scope
- Prototyping before transitioning to official APIs
- One-off data collection for analysis

**Risk levels**:
- Low volume, personal use: Low risk, but still violation
- Moderate use, with proper rate limiting: Medium risk
- High volume or commercial use: High risk of detection and consequences

## Technical Limitations

### 1. Scraping Reliability

**UI Changes Break Scrapers**

Google regularly updates their interface:
- Element selectors become invalid
- Layout changes affect navigation logic
- New anti-bot measures appear
- Features are added or removed

**Frequency**: Major changes every 3-6 months, minor updates weekly

**Mitigation strategies**:
- Use robust selectors (data attributes, semantic HTML)
- Implement multiple selector fallbacks
- Monitor for extraction failures
- Maintain active development to fix breaks

**Reality**: Expect 2-4 major scraper updates per year

---

**Anti-Bot Detection**

Google employs sophisticated bot detection:
- CAPTCHA challenges
- Behavioral analysis (mouse movement, timing)
- Browser fingerprinting
- IP reputation systems
- Rate limiting and throttling

**Detection triggers**:
- Repeated searches from same IP
- Unusual timing patterns
- Missing browser features (headless detection)
- WebDriver property presence
- Unusual request headers or parameters

**Consequences**:
- CAPTCHA blocks (cannot be easily automated)
- Temporary IP bans (hours to days)
- Persistent blocking of IP ranges
- Reduced result quality or completeness

**Mitigation**:
- Residential proxies (expensive, ethically questionable)
- Human-like interaction delays
- Browser fingerprint randomization
- Limit search frequency

**Reality**: Even with mitigations, expect 5-10% failure rate

---

**Dynamic Content Challenges**

Flight data loads asynchronously:
- Initial results appear quickly
- Additional options load progressively
- Prices update in real-time
- Some data requires interaction (expanding details)

**Timing issues**:
- Too fast: Miss data that hasn't loaded
- Too slow: Waste time, increase detection risk
- Variable: Network conditions affect timing

**Mitigation**:
- Explicit waits for specific elements
- Poll for result count stabilization
- Set reasonable timeout maximums
- Handle incomplete data gracefully

**Reality**: 1-3% of searches will timeout or return incomplete data

### 2. Performance Limitations

**Speed**

Selenium scraping is slow:
- Browser launch: 3-5 seconds
- Page navigation: 2-3 seconds
- Content loading: 5-15 seconds
- Data extraction: 1-2 seconds
- **Total per search: 10-25 seconds**

Compare to official APIs: < 1 second per search

**Resource Usage**

Each browser instance consumes:
- Memory: 200-500 MB
- CPU: 10-30% of one core (during active use)
- Disk: Temporary cache and profile data

**Scalability constraints**:
- Single machine: ~5-10 parallel browsers
- Need infrastructure for higher volume
- Cost increases linearly with scale

---

**Data Freshness**

Flight prices change constantly:
- Major price updates: Multiple times daily
- Availability changes: Real-time
- Seat count updates: Minute-by-minute

**Scraping lag**:
- Cannot match real-time API performance
- Results outdated immediately after extraction
- Caching defeats purpose (data is stale)

**Impact**:
- Prices shown may not be bookable
- Best deals missed due to scraping delay
- User frustration from inaccurate information

### 3. Data Completeness Limitations

**Not All Data Is Exposed**

Google Flights UI may not show:
- All available flights (results are filtered)
- Complete fare rules and restrictions
- Detailed baggage policies for all airlines
- Seat selection options
- Fare class details
- Loyalty program information

**Hidden complexity**:
- Consolidator fares not always visible
- Group booking rates unavailable
- Special fare types (student, military) not accessible
- Multi-city complex routing may be limited

---

**Extraction Accuracy**

Parsing challenges lead to errors:
- Text format variations (times, durations)
- Internationalization (different locales)
- Missing or optional fields
- Ambiguous information (which price applies to what)

**Expected accuracy** (theoretical estimates based on typical scraping challenges):
- Critical fields (price, times, airports): 98-99%
- Secondary fields (terminals, amenities): 85-95%
- Optional fields (baggage, seat info): 70-80%

*Note: These are estimates based on common web scraping reliability patterns. Actual accuracy depends on implementation quality, UI stability, and data validation rigor.*

---

**Coverage Limitations**

Not all routes/airlines equally represented:
- Focus on major carriers and routes
- Some regional carriers underrepresented
- International routes may have limited options
- Codeshare complexity not fully captured

### 4. Search Parameter Limitations

**Complex Itineraries**

Challenging to search:
- Multi-city trips (more than 2 segments)
- Open-jaw routes (different return airport)
- Mixed cabin classes
- Specific alliance preferences
- Long-haul with positioning flights

**Workarounds required**:
- Multiple separate searches
- Manual combination of results
- Limited optimization possible

---

**Passenger Type Constraints**

Limited handling of:
- Unaccompanied minors
- Group bookings (9+ passengers)
- Infant specific requirements
- Wheelchair assistance
- Pet transportation

**These require direct airline contact**

---

**Flexible Date Searches**

Google's date grid is useful but:
- Limited to ±3 days typically
- Whole month view may not show all prices
- "Anytime" searches don't cover full year
- Seasonal variations require multiple searches

### 5. Error Handling Challenges

**Network Issues**

Common failure modes:
- Timeouts during page load
- Connection drops mid-scraping
- DNS resolution failures
- Proxy connection issues

**Frequency**: 2-5% of attempts

**Recovery**:
- Implement retry logic with exponential backoff
- Distinguish transient vs. permanent failures
- Maximum retry limits to avoid infinite loops

---

**Parsing Failures**

When extraction fails:
- Partial data extracted
- Corrupt or nonsensical values
- Missing required fields
- Inconsistent data structures

**Causes**:
- UI changes not yet adapted to
- Unusual flight configurations
- A/B testing of new UI features
- Region-specific variations

**Handling**:
- Validate all extracted data
- Log failures for later analysis
- Return error states rather than bad data
- Skip incomplete records with warnings

---

**CAPTCHA Blocks**

When CAPTCHA appears:
- Cannot programmatically solve (terms violation)
- Human intervention required
- Search session invalidated
- May indicate IP is flagged

**Recovery**:
- No automated solution
- Requires manual solving or IP change
- Reduce request rate to prevent recurrence

## Comparison: Scraping vs. API Limitations

| Limitation | Scraping | Official APIs |
|------------|----------|---------------|
| Legal/ToS Risk | **HIGH** - Violates ToS | None - Compliant |
| Reliability | **LOW** - 90-95% | High - 99%+ |
| Speed | **SLOW** - 10-25s | Fast - <1s |
| Data Freshness | **DELAYED** - Seconds old | Real-time |
| Coverage | **VARIES** - UI dependent | Contractual guarantees |
| Cost | Infrastructure + dev time | Per-request pricing |
| Maintenance | **HIGH** - Constant updates | Low - Stable APIs |
| Scalability | **LIMITED** - Hardware bound | High - API designed for scale |
| Support | None - DIY | Documentation + support |

## Edge Cases and Special Scenarios

### Overnight Flights

Flights departing before midnight, arriving after:
- Arrival date is next day
- Duration calculation must account for date change
- Timezone complexity increases

### Timezone Handling

Critical considerations:
- All times must include timezone
- Daylight saving time transitions
- Crossing international date line
- Display vs. storage timezone

**Common bugs**:
- Comparing times in different timezones
- Not accounting for DST changes
- Using local time instead of UTC for storage

### International Routes

Additional complexity:
- Multiple languages in airline names
- Currency conversion and display
- Different airport name conventions
- Visa requirements (not in flight data)

### Codeshare Flights

Single flight with multiple flight numbers:
- Operating carrier vs. marketing carrier
- Which airline to display
- Loyalty program implications
- Pricing differences for same flight

### Seasonal Variations

Flight patterns change:
- Summer vs. winter schedules
- Holiday demand and pricing
- Route availability (seasonal routes)
- Aircraft type changes

## Known Failure Modes

### 1. Silent Failures

Most dangerous - system thinks it succeeded but:
- Extracted wrong data (wrong flight matched)
- Missed price changes
- Incomplete results thought to be complete
- Stale data served as current

**Prevention**:
- Comprehensive data validation
- Cross-check with expected patterns
- Timestamp all data with extraction time
- Sanity checks on results (expected price ranges, durations)

### 2. Cascade Failures

One failure triggers others:
- Initial scraping fails → retry storm
- One blocked IP → others overloaded
- Parser error → corrupts database
- Memory leak → system instability

**Prevention**:
- Circuit breaker patterns
- Rate limiting at multiple levels
- Fail fast and isolate errors
- Resource limits and monitoring

### 3. Data Drift

Extracted data gradually becomes incorrect:
- UI changes slowly break parser
- New data fields appear, ignored
- Old fields removed, parser breaks
- Assumptions invalidated

**Detection**:
- Monitor extraction success rates
- Compare results to spot checks
- Alert on sudden data pattern changes
- Regular manual verification

## Recommendations for Managing Limitations

### 1. Set Appropriate Expectations

**Do not promise**:
- 100% uptime or reliability
- Real-time price guarantees
- Comprehensive coverage
- Production-grade stability

**Be transparent about**:
- ToS violation risks
- Potential for breaks and downtime
- Data accuracy limitations
- Maintenance requirements

### 2. Implement Robust Error Handling

- Assume failures will happen frequently
- Graceful degradation where possible
- Comprehensive logging for debugging
- User-friendly error messages

### 3. Plan for Maintenance

- Budget time for regular updates
- Monitor for breakages proactively
- Version scrapers for rollback capability
- Document changes and fixes

### 4. Consider Migration Path

**Start with scraping only if**:
- No suitable API exists
- Volume is very low
- Temporary/experimental use
- Educational purpose

**Always have plan to migrate to**:
- Official APIs when available
- Alternative data sources
- Manual processes if needed

### 5. Implement Defense in Depth

- Multiple selector strategies
- Fallback data sources
- Caching for resilience
- Manual override capabilities

## When NOT to Use Scraping

Scraping is inappropriate for:

1. **High-stakes applications**: Where accuracy is critical
2. **Commercial services**: Legal risk too high
3. **High-volume needs**: Performance inadequate
4. **Production systems**: Reliability too low
5. **Long-term projects**: Maintenance burden excessive
6. **Customer-facing features**: Cannot guarantee service level

In these cases, **use official APIs** despite limitations and costs.

## Conclusion

Programmatic flight search via scraping is fundamentally constrained by:
- Legal prohibitions (ToS violations)
- Technical fragility (UI changes)
- Performance limitations (slow, resource-heavy)
- Data quality issues (incomplete, stale)

These limitations are not fully solvable through technical means. They are inherent to the approach of scraping consumer-facing web interfaces.

**For serious applications, official APIs are strongly recommended** despite their own limitations (cost, coverage, approval process).

Scraping should be limited to:
- Learning and education
- Short-term research
- Prototyping before API integration
- Personal use cases

Always implement with full awareness of limitations and risks.

## Next Steps

1. Review technical approach (see `approach.md`)
2. Understand data model requirements (see `data-model.md`)
3. Set up development environment (see `getting-started.md`)
4. Implement with comprehensive error handling
5. Monitor and maintain proactively

## References

- Google Terms of Service
- Computer Fraud and Abuse Act (CFAA) implications
- Web scraping ethics and best practices
- Official API alternatives documentation
