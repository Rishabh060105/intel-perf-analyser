# Intel CPU Performance Analyzer

A powerful tool for analyzing and optimizing Intel CPU performance using AI-powered analysis and recommendations. This application processes performance log data to identify bottlenecks, thermal issues, and optimization opportunities in Intel processors.

## Features

- **AI-Powered Analysis**: Utilizes Google's Gemini 1.5 Flash model for intelligent performance analysis
- **Comprehensive Reporting**: Generates detailed optimization reports with actionable insights
- **Performance Metrics**: Analyzes key metrics including:
  - Thermal Headroom
  - L3 Cache Misses
  - CPU Utilization
  - C-State Residency
- **Structured Output**: Produces well-formatted markdown reports in the `output/` directory

## Prerequisites

- Python 3.8+
- Google API Key with access to Gemini models
- pip (Python package manager)

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/intel_perf_analyzer.git
   cd intel_perf_analyzer
   ```

2. Create and activate a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

4. Create a `.env` file in the project root and add your Google API key:
   ```
   GOOGLE_API_KEY=your_google_api_key_here
   ```

## Usage

1. Place your CPU performance log data in `data/performance_log.csv`
2. Run the analyzer:
   ```bash
   python main.py
   ```
3. View the generated report in `output/optimization_report.md`

## Project Structure

```
intel_perf_analyzer/
├── data/                    # Directory for input performance logs
│   └── performance_log.csv  # Input performance log file
├── output/                  # Directory for generated reports
│   └── optimization_report.md  # Generated optimization report
├── agents.py               # Defines the AI agents for analysis
├── tasks.py                # Defines the analysis tasks
├── main.py                 # Main application entry point
├── requirements.txt        # Project dependencies
└── .env                   # Environment variables (not version controlled)
```

## Dependencies

- `crewai`: Framework for creating AI agents and workflows
- `langchain-google-genai`: Integration with Google's Gemini models
- `python-dotenv`: For loading environment variables

## Output

The application generates a comprehensive markdown report (`optimization_report.md`) containing:

1. **Executive Summary**: High-level overview of performance issues
2. **Detailed Analysis**: In-depth examination of identified bottlenecks
3. **Actionable Recommendations**: Specific steps to optimize performance

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Built with [CrewAI](https://www.crewai.com/)
- Powered by Google's Gemini AI models
