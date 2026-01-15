# Contributing to Phrase MCP Server

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## Code of Conduct

Be respectful and constructive in all interactions. We're here to build something useful together.

## How to Contribute

### Reporting Bugs

- Check if the bug has already been reported in Issues
- Use a clear and descriptive title
- Describe the steps to reproduce the problem
- Include error messages and logs if applicable
- Mention your Python version and OS

### Suggesting Features

- Check if the feature has already been suggested
- Clearly describe the feature and its use case
- Explain why this feature would be useful to most users

### Pull Requests

1. Fork the repository
2. Create a new branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests if applicable
5. Ensure code follows the existing style
6. Update documentation as needed
7. Commit your changes (`git commit -m 'Add amazing feature'`)
8. Push to the branch (`git push origin feature/amazing-feature`)
9. Open a Pull Request

### Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/phrase-mcp-server.git
cd phrase-mcp-server

# Install dependencies
uv sync

# Run tests
uv run pytest
```

### Code Style

- Use type hints
- Follow PEP 8
- Write descriptive commit messages
- Add docstrings to functions and classes
- Keep functions focused and small

## Questions?

Feel free to open an issue for any questions about contributing!
