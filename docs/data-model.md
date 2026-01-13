# Data Model

This document defines the data structures, schemas, and parsing strategies for flight search results. Understanding the data model is essential for building consistent extraction and storage systems.

## Core Entities

### 1. Search Query

Represents the input parameters for a flight search.

*Note: The following uses pseudo-code notation to illustrate the data structure. See the implementation section for actual Python class definitions with proper type hints.*

```python
SearchQuery {
    # Origin
    origin_airport: str          # IATA code (e.g., "JFK", "LAX")
    origin_city: str             # Optional city name
    
    # Destination
    destination_airport: str     # IATA code
    destination_city: str        # Optional city name
    
    # Dates
    departure_date: date         # YYYY-MM-DD
    return_date: date | None     # None for one-way trips
    
    # Passengers
    adults: int                  # Default: 1
    children: int                # Default: 0
    infants_in_seat: int        # Default: 0
    infants_on_lap: int         # Default: 0
    
    # Preferences
    cabin_class: CabinClass      # ECONOMY, PREMIUM_ECONOMY, BUSINESS, FIRST
    stops: StopFilter            # ANY, NONSTOP, ONE_STOP_OR_FEWER
    airlines: list[str]          # Empty = all airlines
    max_duration_minutes: int | None
    
    # Sorting
    sort_by: SortOption          # BEST, PRICE, DURATION, DEPARTURE_TIME, ARRIVAL_TIME
    
    # Metadata
    search_id: str               # Unique identifier for this search
    timestamp: datetime          # When search was created
    currency: str                # Preferred currency (e.g., "USD")
    locale: str                  # Language/region (e.g., "en-US")
}
```

**Enumerations**:
```python
CabinClass {
    ECONOMY,
    PREMIUM_ECONOMY,
    BUSINESS,
    FIRST
}

StopFilter {
    ANY,
    NONSTOP,
    ONE_STOP_OR_FEWER
}

SortOption {
    BEST,              # Google's recommended balance
    PRICE,             # Cheapest first
    DURATION,          # Shortest first
    DEPARTURE_TIME,    # Earliest first
    ARRIVAL_TIME       # Earliest first
}
```

### 2. Flight Option

Represents a complete flight itinerary (outbound and optional return).

```python
FlightOption {
    # Identification
    option_id: str               # Unique within search results
    search_query_id: str         # Links back to search
    
    # Segments
    outbound_segment: FlightSegment
    return_segment: FlightSegment | None
    
    # Pricing
    total_price: Price
    price_per_passenger: dict[PassengerType, Price]
    price_breakdown: PriceBreakdown | None
    
    # Metadata
    is_best_option: bool         # Google's "best" recommendation
    carbon_emissions: CarbonEmissions | None
    
    # Booking
    booking_url: str
    booking_provider: str        # e.g., "airline.com", "expedia.com"
    booking_providers_count: int # Number of booking options
    
    # Extraction metadata
    extracted_at: datetime
    position_in_results: int
}
```

### 3. Flight Segment

Represents one direction of travel (may include connections).

```python
FlightSegment {
    # Identification
    segment_id: str
    
    # Route
    origin: Airport
    destination: Airport
    
    # Timing
    departure_time: datetime     # With timezone
    arrival_time: datetime       # With timezone
    duration_minutes: int        # Total travel time
    
    # Flights (legs)
    legs: list[FlightLeg]        # Individual flights if connections exist
    
    # Stops
    stop_count: int
    stop_airports: list[Airport]
    layover_durations: list[int] # Minutes at each stop
    
    # Aircraft and Amenities
    aircraft_types: list[str]    # One per leg
    wifi_available: bool | None
    power_outlets: bool | None
    in_flight_entertainment: bool | None
    
    # Baggage (if available)
    carry_on_included: bool | None
    checked_bag_included: bool | None
    
    # Status
    overnight_layover: bool
    airport_change: bool         # Different airports in layover city
}
```

### 4. Flight Leg

Represents a single physical flight (no stops).

```python
FlightLeg {
    # Identification
    leg_id: str
    
    # Flight Details
    airline: Airline
    flight_number: str           # e.g., "AA1234"
    operating_airline: Airline | None  # If codeshare
    
    # Route
    origin: Airport
    destination: Airport
    
    # Timing
    departure_time: datetime
    arrival_time: datetime
    duration_minutes: int
    
    # Terminal Information
    departure_terminal: str | None
    arrival_terminal: str | None
    
    # Aircraft
    aircraft_type: str           # e.g., "Boeing 737-800"
    aircraft_code: str           # IATA code (e.g., "738")
    
    # Seat and Service
    cabin_class_actual: CabinClass
    booking_class: str | None    # Fare class code (e.g., "Y", "J")
}
```

### 5. Airport

```python
Airport {
    # Identification
    iata_code: str               # 3-letter code (e.g., "JFK")
    icao_code: str | None        # 4-letter code (e.g., "KJFK")
    
    # Names
    name: str                    # Full name
    city: str
    country: str
    
    # Location
    latitude: float | None
    longitude: float | None
    timezone: str                # IANA timezone (e.g., "America/New_York")
}
```

### 6. Airline

```python
Airline {
    # Identification
    iata_code: str               # 2-letter code (e.g., "AA")
    icao_code: str | None        # 3-letter code (e.g., "AAL")
    
    # Name
    name: str                    # Full name (e.g., "American Airlines")
    
    # Details
    alliance: str | None         # "Star Alliance", "oneworld", "SkyTeam"
    logo_url: str | None
}
```

### 7. Price

```python
Price {
    amount: Decimal              # Exact decimal value
    currency: str                # ISO 4217 code (e.g., "USD")
    
    # Display
    formatted: str               # e.g., "$1,234.56"
    
    # Context
    price_type: PriceType        # TOTAL, PER_PASSENGER, BASE_FARE, TAXES
}

PriceType {
    TOTAL,
    PER_PASSENGER,
    BASE_FARE,
    TAXES_AND_FEES
}

PriceBreakdown {
    base_fare: Price
    taxes: list[Tax]
    fees: list[Fee]
    total: Price
}

Tax {
    name: str                    # e.g., "US Transportation Tax"
    code: str | None             # e.g., "US"
    amount: Price
}

Fee {
    name: str                    # e.g., "Carrier-imposed charge"
    amount: Price
}
```

### 8. Carbon Emissions

```python
CarbonEmissions {
    total_kg: float              # Total CO2 equivalent in kg
    per_passenger_kg: float
    
    # Comparison
    vs_typical_percent: int      # e.g., +15 or -25 compared to typical
    
    # Source
    methodology: str | None      # How calculated
}
```

### 9. Search Results Collection

```python
SearchResults {
    # Reference
    search_query: SearchQuery
    
    # Results
    flight_options: list[FlightOption]
    total_results: int
    
    # Metadata
    search_completed_at: datetime
    duration_seconds: float
    
    # Filters applied (post-search)
    filters_active: dict[str, Any]
    
    # Pagination
    page_number: int
    has_more_results: bool
    
    # Status
    success: bool
    error_message: str | None
    warnings: list[str]          # e.g., "Some results may be outdated"
}
```

## Data Extraction Strategy

### HTML/DOM Parsing Approach

Google Flights renders flight data client-side. Key extraction strategies:

#### 1. Identify Container Elements

**Flight cards**: Each result is typically in a container element
- Look for repeated structural patterns
- Common attributes: `role="listitem"`, `data-*` attributes
- Consistent nesting: Card → Header → Details → Price

#### 2. Hierarchical Extraction

Extract data in order of specificity:
1. Find all flight card containers
2. For each card, extract segments
3. For each segment, extract legs
4. For each leg, extract details
5. Extract pricing information separately

#### 3. Text vs. Attribute Extraction

**Prefer attributes** when available:
- `data-price="234.56"` more reliable than parsing "$234.56"
- `data-duration="375"` better than parsing "6h 15m"
- ARIA labels often contain structured information

**Text parsing** when necessary:
- Use regular expressions for consistent patterns
- Handle multiple formats (e.g., "6h 15m", "6:15", "375 min")
- Account for internationalization

#### 4. Handling Dynamic Content

**Wait strategies**:
- Wait for specific elements indicating data loaded
- Check for absence of loading spinners
- Verify minimum expected result count

**Staleness handling**:
- Re-query elements after state changes
- Detect when elements are no longer attached to DOM
- Implement retry logic for transient failures

### Data Validation

Validate extracted data against expected constraints:

**Required fields**:
- Every FlightOption must have at least one segment
- Every segment must have origin, destination, times
- Price must have amount and currency

**Logical consistency**:
- Arrival time > departure time (accounting for timezones)
- Duration matches time difference
- Stop count matches number of legs minus one
- Total price >= sum of known components

**Data types**:
- Dates are valid and not in distant past
- Prices are positive
- IATA codes are 2-3 letters
- Phone numbers and URLs match expected formats

### Handling Missing Data

Gracefully handle incomplete data:

**Optional fields**: Clearly marked as `None` or `null`
**Required fields**: 
- Log warning if missing
- Skip record if critical field absent
- Provide partial data with warning flag

**Examples**:
- Terminal information often missing for smaller airports
- Baggage details may not be displayed
- Carbon emissions might not be calculated for all routes

## Data Storage Considerations

### Schema Design

**Relational database approach**:
```sql
Tables:
- searches (search parameters and metadata)
- flight_options (top-level results)
- segments (outbound/return legs)
- legs (individual flights)
- airports (reference data)
- airlines (reference data)
```

**Document database approach**:
```json
{
  "search_query": {...},
  "results": [
    {
      "option_id": "...",
      "outbound": {...nested segment...},
      "return": {...nested segment...},
      "price": {...}
    }
  ]
}
```

**Recommendation**: Document-oriented for flexibility, with indexed fields for queries.

### Indexing Strategy

Create indexes on:
- `search_query.origin_airport` + `destination_airport` + `departure_date`
- `flight_option.total_price.amount` for price sorting
- `extracted_at` for freshness queries
- `search_id` for retrieving related results

### Data Retention

Flight data becomes stale quickly:
- Prices change multiple times per day
- Availability updates in real-time
- Historical data useful for trend analysis but not bookings

**Suggested retention**:
- Active searches: 30 minutes to 1 hour
- Historical analysis: Aggregate and downsample to daily averages
- Archive raw data after 7 days

## Example Data Flow

```
User Input: "New York to Los Angeles, March 15-22, 2 adults"
    ↓
SearchQuery Object Created
    ↓
Selenium/Apify Executes Search
    ↓
HTML/JSON Response Retrieved
    ↓
Parser Extracts Flight Cards
    ↓
For Each Card:
    - Create FlightOption
    - Parse outbound and return segments
    - Extract legs from each segment
    - Parse pricing information
    - Validate data completeness
    ↓
SearchResults Object Created
    ↓
Store in Database
    ↓
Return to User
```

## Schema Evolution

As Google Flights UI changes:
- **Version schemas**: Tag data with extractor version
- **Backward compatibility**: Old data remains valid
- **Migration scripts**: Update historical data if needed
- **Deprecation warnings**: Mark fields before removal

## Next Steps

1. Review technical approach (see `approach.md`)
2. Understand limitations (see `limitations.md`)
3. Implement data classes/models in chosen language
4. Create validation functions
5. Build parsers with extensive error handling
6. Test with diverse search scenarios

## References

- Google Flights URL structure and parameters
- IATA airport and airline codes database
- ISO standards: Currency (4217), Country (3166), Datetime (8601)
- Timezone database (IANA)
