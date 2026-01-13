# Getting Started

This guide walks through setting up a development environment for programmatic flight search exploration using Python, Selenium, and Apify. This is intended for educational and research purposes only.

## Prerequisites

### System Requirements

- **Operating System**: Linux, macOS, or Windows 10/11
- **RAM**: Minimum 4 GB (8 GB recommended for running browsers)
- **Disk Space**: 2 GB for tools and dependencies
- **Internet**: Stable connection required

### Required Knowledge

- Python programming (intermediate level)
- Basic web technologies (HTML, CSS, JavaScript concepts)
- Command line/terminal usage
- Understanding of HTTP and web requests
- Git version control basics

### Legal and Ethical Prerequisites

⚠️ **IMPORTANT**: Before proceeding, understand that:

1. Web scraping Google Flights violates their Terms of Service
2. This guide is for educational purposes only
3. You are responsible for ensuring compliance with all applicable laws
4. Commercial use is explicitly discouraged
5. Consider official APIs for any production use case

**By proceeding, you acknowledge these constraints.**

## Installation

### 1. Python Environment Setup

**Install Python 3.9 or later**

```bash
# Check current Python version
python3 --version

# If needed, install Python (example for Ubuntu/Debian)
sudo apt-get update
sudo apt-get install python3.9 python3.9-venv python3-pip

# For macOS with Homebrew
brew install python@3.9

# For Windows, download from python.org
```

**Create virtual environment**

```bash
# Navigate to project directory
cd programmatic-flight-search

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# Linux/macOS:
source venv/bin/activate

# Windows:
venv\Scripts\activate

# Verify activation (should show venv path)
which python
```

### 2. Install Core Dependencies

**Create requirements.txt**

```txt
# Web Scraping
selenium==4.15.2
webdriver-manager==4.0.1

# HTTP and Requests
requests==2.31.0
urllib3==2.1.0

# HTML Parsing (fallback/analysis)
beautifulsoup4==4.12.2
lxml==4.9.3

# Data Processing
pandas==2.1.4
python-dateutil==2.8.2

# Utilities
python-dotenv==1.0.0
pydantic==2.5.2

# Apify Integration (optional)
apify-client==1.4.0

# Testing (optional)
pytest==7.4.3
pytest-asyncio==0.21.1

# Logging and Monitoring
structlog==23.2.0
```

**Install dependencies**

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Browser and WebDriver Setup

**Option A: Automatic WebDriver Management (Recommended)**

Using `webdriver-manager` (already in requirements.txt):

```python
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Automatically downloads and manages ChromeDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
```

**Option B: Manual ChromeDriver Installation**

1. Check Chrome version: `google-chrome --version` or `chrome://version`
2. Download matching ChromeDriver from: https://chromedriver.chromium.org/
3. Add to PATH or specify path in code

**Install Chrome/Chromium**

```bash
# Ubuntu/Debian
sudo apt-get install chromium-browser

# macOS
brew install --cask google-chrome

# Windows: Download from google.com/chrome
```

**Verify Installation**

```bash
# Check Chrome installation
google-chrome --version
# or
chromium-browser --version

# Test Selenium (quick check)
python -c "from selenium import webdriver; from webdriver_manager.chrome import ChromeDriverManager; from selenium.webdriver.chrome.service import Service; driver = webdriver.Chrome(service=Service(ChromeDriverManager().install())); print('✅ Success'); driver.quit()"

# For better error handling, use the test script instead:
# python examples/test_selenium.py
```

### 4. Apify Setup (Optional)

If using Apify for scraping:

**Sign up for Apify**
1. Visit https://apify.com
2. Create free account (includes free tier with limited usage)
3. Navigate to Settings → Integrations → API Token
4. Copy your API token

**Configure API token**

```bash
# Create .env file in project root
echo "APIFY_API_TOKEN=your_token_here" > .env

# .env file should contain:
APIFY_API_TOKEN=apify_api_xxxxxxxxxxxxxxxxxxxxxxxx
```

**Test Apify connection**

```python
from apify_client import ApifyClient
import os
from dotenv import load_dotenv

load_dotenv()
client = ApifyClient(os.getenv('APIFY_API_TOKEN'))

# Test connection
user_info = client.user().get()
print(f"Connected as: {user_info.get('username')}")
```

## Project Structure

Recommended directory layout:

```
programmatic-flight-search/
├── README.md
├── docs/
│   ├── approach.md
│   ├── data-model.md
│   ├── limitations.md
│   └── getting-started.md
├── src/
│   ├── __init__.py
│   ├── models/              # Data models (SearchQuery, FlightOption, etc.)
│   │   ├── __init__.py
│   │   ├── search.py
│   │   └── flight.py
│   ├── scrapers/            # Scraping implementations
│   │   ├── __init__.py
│   │   ├── selenium_scraper.py
│   │   └── apify_scraper.py
│   ├── parsers/             # HTML/data parsing logic
│   │   ├── __init__.py
│   │   └── flight_parser.py
│   └── utils/               # Helper functions
│       ├── __init__.py
│       ├── timing.py
│       └── validators.py
├── tests/                   # Unit and integration tests
│   ├── __init__.py
│   └── test_parsers.py
├── examples/                # Example usage scripts
│   ├── simple_search.py
│   └── compare_routes.py
├── data/                    # Data storage (gitignored)
│   └── .gitkeep
├── logs/                    # Log files (gitignored)
│   └── .gitkeep
├── .env                     # Environment variables (gitignored)
├── .gitignore
├── requirements.txt
└── setup.py
```

**Create directories**

```bash
mkdir -p src/{models,scrapers,parsers,utils} tests examples data logs
touch src/__init__.py src/models/__init__.py src/scrapers/__init__.py
touch src/parsers/__init__.py src/utils/__init__.py tests/__init__.py
```

**Create .gitignore**

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# IDEs
.vscode/
.idea/
*.swp
*.swo

# Environment
.env

# Data and Logs
data/*
!data/.gitkeep
logs/*
!logs/.gitkeep

# OS
.DS_Store
Thumbs.db

# Selenium
chromedriver
geckodriver

# Test artifacts
.pytest_cache/
.coverage
htmlcov/
```

## Basic Configuration

### 1. Environment Variables

Create `.env` file:

```bash
# Apify (if using)
APIFY_API_TOKEN=your_token_here

# Selenium Configuration
HEADLESS_BROWSER=true
BROWSER_TYPE=chrome
IMPLICIT_WAIT=10

# Rate Limiting
MIN_REQUEST_DELAY=5
MAX_REQUEST_DELAY=10

# Logging
LOG_LEVEL=INFO
LOG_FILE=logs/scraper.log

# Data Storage
DATA_DIR=data
CACHE_ENABLED=true
CACHE_EXPIRY_MINUTES=30
```

### 2. Logging Configuration

Create `src/utils/logging_config.py`:

```python
import logging
import structlog
from pathlib import Path

def configure_logging(log_level="INFO", log_file=None):
    """Configure structured logging."""
    
    # Create logs directory if needed
    if log_file:
        Path(log_file).parent.mkdir(parents=True, exist_ok=True)
    
    logging.basicConfig(
        format="%(message)s",
        level=getattr(logging, log_level.upper()),
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_file) if log_file else logging.NullHandler()
        ]
    )
    
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.JSONRenderer()
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )
    
    return structlog.get_logger()
```

## Verification

### 1. Test Selenium Setup

Create `examples/test_selenium.py`:

```python
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

def test_selenium():
    """Verify Selenium is working correctly."""
    
    # Configure Chrome options
    chrome_options = Options()
    chrome_options.add_argument("--headless")  # Run without GUI
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    
    # Initialize driver
    print("Initializing Chrome WebDriver...")
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=chrome_options
    )
    
    try:
        # Navigate to a test page
        print("Navigating to test page...")
        driver.get("https://www.example.com")
        
        # Wait for page load
        time.sleep(2)
        
        # Verify page title
        title = driver.title
        print(f"Page title: {title}")
        
        if "Example" in title:
            print("✅ Selenium is working correctly!")
            return True
        else:
            print("❌ Unexpected page title")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    finally:
        driver.quit()
        print("Driver closed.")

if __name__ == "__main__":
    test_selenium()
```

Run the test:

```bash
python examples/test_selenium.py
```

### 2. Test Apify Connection (if using)

Create `examples/test_apify.py`:

```python
from apify_client import ApifyClient
import os
from dotenv import load_dotenv

def test_apify():
    """Verify Apify connection is working."""
    
    load_dotenv()
    api_token = os.getenv('APIFY_API_TOKEN')
    
    if not api_token:
        print("❌ APIFY_API_TOKEN not found in .env file")
        return False
    
    try:
        client = ApifyClient(api_token)
        
        # Get user info
        user_info = client.user().get()
        username = user_info.get('username', 'Unknown')
        
        print(f"✅ Connected to Apify as: {username}")
        
        # Check available actors (optional)
        print("\nListing available actors...")
        # Note: This would require store access or your own actors
        
        return True
        
    except Exception as e:
        print(f"❌ Error connecting to Apify: {e}")
        return False

if __name__ == "__main__":
    test_apify()
```

Run the test:

```bash
python examples/test_apify.py
```

## Next Steps

Now that your environment is set up:

1. **Review Documentation**:
   - Read `docs/approach.md` for technical implementation details
   - Study `docs/data-model.md` to understand data structures
   - Review `docs/limitations.md` to understand constraints

2. **Start Small**:
   - Begin with simple Selenium test (navigate to Google Flights)
   - Extract a single flight result manually
   - Build parsing logic incrementally

3. **Implement Data Models**:
   - Create Pydantic models based on `data-model.md`
   - Add validation logic
   - Write unit tests

4. **Build Core Scraper**:
   - Start with basic navigation
   - Add wait logic for dynamic content
   - Implement extraction for one field at a time
   - Test with multiple search scenarios

5. **Add Error Handling**:
   - Implement retry logic
   - Add comprehensive logging
   - Handle timeouts and failures gracefully

6. **Consider Official APIs**:
   - Research Amadeus, Skyscanner, or other APIs
   - Evaluate cost vs. scraping maintenance
   - Plan migration strategy

## Troubleshooting

### Chrome/ChromeDriver Issues

**Error: "ChromeDriver version mismatch"**
- Solution: Use webdriver-manager for automatic version management
- Or: Manually download matching ChromeDriver version

**Error: "Chrome not found"**
- Solution: Ensure Chrome/Chromium is installed and in PATH

**Headless mode issues**
- Try disabling headless to see what's happening
- Add `--disable-gpu` flag for some systems

### Selenium Timeouts

**Page won't load**
- Increase implicit wait time
- Use explicit waits for specific elements
- Check network connectivity

**Element not found**
- Wait for dynamic content to load
- Verify selectors haven't changed
- Use browser dev tools to inspect elements

### Apify Issues

**Authentication failed**
- Verify API token is correct
- Check token permissions in Apify console
- Ensure .env file is loaded correctly

**Rate limiting**
- Check Apify usage limits on free tier
- Upgrade account if needed
- Implement request throttling

## Resources

### Documentation
- Selenium: https://www.selenium.dev/documentation/
- Apify: https://docs.apify.com/
- Python Requests: https://requests.readthedocs.io/

### Learning
- Web scraping ethics: https://scraping.pro/web-scraping-ethics/
- Legal considerations: Research CFAA and local laws
- XPath tutorial: https://www.w3schools.com/xml/xpath_intro.asp

### Alternative APIs
- Amadeus for Developers: https://developers.amadeus.com/
- Skyscanner API: https://partners.skyscanner.net/
- Tequila Kiwi API: https://tequila.kiwi.com/

## Support

This is an educational project with no official support. However:

- Review documentation thoroughly before asking questions
- Check existing issues if using a public repository
- Contribute improvements via pull requests
- Share learnings with the community

## Legal Reminder

⚠️ **This guide enables activities that violate Google's Terms of Service.**

Use responsibly:
- Educational and research purposes only
- Low volume, personal use
- Do not commercialize
- Respect rate limits
- Consider ethical implications

**For production use, always prefer official APIs.**
