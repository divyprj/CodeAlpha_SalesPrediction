# Contributing to Sales Prediction

Thank you for your interest in contributing to the Sales Prediction project! We welcome all contributions, from bug fixes and improvements to new features and documentation.

## How to Contribute

### 1. Report Bugs
If you find a bug, please create a GitHub Issue using the bug report template. Be sure to include steps to reproduce, environment info, and actual vs expected behavior.

### 2. Suggest Enhancements
For feature requests or enhancements, please open a GitHub Issue using the feature request template.

### 3. Submit Pull Requests
To submit code changes:
1. Fork this repository.
2. Create a new branch for your feature or bug fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Run `install.bat` to set up your environment.
4. Implement your changes.
5. Format your code with `black`:
   ```bash
   black src/ tests/
   ```
6. Run linter and tests to make sure everything passes:
   ```bash
   # Run tests
   pytest tests/
   ```
7. Ensure all commits conform to clean commit guidelines (group by logical changes).
8. Push your branch and open a Pull Request using the PR template.

## Development Setup

We provide standard Windows scripts to make development easier:
- `install.bat`: Set up virtual environment and install dependencies.
- `run.bat`: Run the prediction tool.
- `test.bat`: Run unit tests.
- `uninstall.bat`: Clean up virtual environment.

## Code Standards
- Keep your code clean, modular, and well-documented.
- Write unit tests for new features.
- Avoid introducing any em spaces or special characters in the repository files.
