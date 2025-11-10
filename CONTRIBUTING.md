# Contributing to DataSpark

Thank you for your interest in contributing to DataSpark! This document provides guidelines and instructions for contributing to the project.

## Ways to Contribute

- 🐛 **Report Bugs**: Open an issue describing the bug
- 💡 **Suggest Features**: Share ideas for new features or improvements
- 📝 **Improve Documentation**: Fix typos, clarify instructions, add examples
- 🔧 **Submit Code**: Fix bugs or implement new features
- 🧪 **Test**: Try the demo and provide feedback
- 🌟 **Share**: Star the repo and share with others

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/DataSpark.git
   cd DataSpark
   ```
3. Create a branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```
4. Make your changes
5. Test your changes
6. Commit and push
7. Open a Pull Request

## Development Setup

### Prerequisites

- Docker and Docker Compose
- Git
- Python 3.8+ (for LangChain examples)
- Node.js (for n8n workflow development)

### Local Development

1. Start services:
   ```bash
   ./start.sh
   ```

2. Make changes to workflows, agents, or documentation

3. Test your changes:
   ```bash
   # Test workflow
   curl -X POST http://localhost:5678/webhook/evaluate-idea \
     -H "Content-Type: application/json" \
     -d '{"idea": "Test idea"}'
   ```

4. Verify services are running:
   ```bash
   docker-compose ps
   ```

## Contribution Guidelines

### Code Style

- **Python**: Follow PEP 8 style guide
- **JavaScript**: Use consistent indentation (2 spaces)
- **JSON**: Properly formatted and validated
- **Markdown**: Use consistent heading levels and formatting

### Commit Messages

Write clear, descriptive commit messages:

```
Add feature: Bio-economy knowledge base seeding

- Create script to populate Qdrant with sample data
- Add 100 bio-economy research papers
- Update documentation with seeding instructions
```

Format:
- Use present tense ("Add feature" not "Added feature")
- Start with a verb
- Keep first line under 50 characters
- Add detailed description if needed

### Pull Request Process

1. **Update Documentation**: If your change affects usage, update relevant docs
2. **Test Thoroughly**: Ensure your changes work as expected
3. **Describe Changes**: Write a clear PR description explaining:
   - What problem does it solve?
   - How does it solve it?
   - Any breaking changes?
4. **Link Issues**: Reference related issues using `#issue-number`
5. **Be Responsive**: Address review comments promptly

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Performance improvement
- [ ] Code refactoring

## Testing
How was this tested?

## Screenshots (if applicable)

## Checklist
- [ ] Code follows project style guidelines
- [ ] Documentation updated
- [ ] Changes tested locally
- [ ] No breaking changes (or documented)
```

## Areas for Contribution

### High Priority

1. **Additional Use Cases**
   - Create workflows for different domains
   - Add industry-specific evaluation criteria
   - Document new use cases

2. **Enhanced Workflows**
   - Multi-agent collaboration
   - Advanced RAG patterns
   - Real-time data integration

3. **Performance Optimization**
   - Caching strategies
   - Batch processing
   - Response time improvements

4. **Documentation**
   - Video tutorials
   - Step-by-step guides
   - Troubleshooting guides

### Medium Priority

5. **Integration Examples**
   - Additional LLM providers (Anthropic, Cohere, etc.)
   - Alternative vector databases
   - External API integrations

6. **UI/UX Improvements**
   - Dashboard for evaluations
   - Visualization of results
   - Interactive demos

7. **Testing**
   - Unit tests for agents
   - Integration tests for workflows
   - Performance benchmarks

### Low Priority

8. **Monitoring**
   - Metrics collection
   - Performance dashboards
   - Alert systems

9. **Deployment**
   - Kubernetes manifests
   - Cloud deployment guides
   - CI/CD pipelines

## Reporting Issues

### Bug Reports

Include:
- **Description**: Clear description of the bug
- **Steps to Reproduce**: Exact steps to reproduce
- **Expected Behavior**: What should happen
- **Actual Behavior**: What actually happens
- **Environment**: OS, Docker version, browser, etc.
- **Logs**: Relevant error messages or logs

### Feature Requests

Include:
- **Use Case**: Why is this feature needed?
- **Proposed Solution**: How should it work?
- **Alternatives**: Other approaches considered
- **Examples**: Similar features in other tools

## Code Review Process

1. Maintainers will review PRs within 1 week
2. Feedback will be provided as comments
3. Make requested changes and push updates
4. Once approved, PR will be merged

## Community Guidelines

- Be respectful and inclusive
- Provide constructive feedback
- Help others learn and grow
- Follow the Code of Conduct

## Questions?

- Open an issue for questions
- Join discussions in existing issues
- Check documentation first

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Project documentation

Thank you for contributing to DataSpark! 🚀
