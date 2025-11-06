# Contributing to Text to Voice Agent

Thank you for your interest in contributing to the Text to Voice Agent project! 🎉

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, etc.)

### Suggesting Enhancements

We welcome feature suggestions! Please open an issue describing:
- The enhancement you'd like to see
- Why it would be useful
- Possible implementation approach

### Pull Requests

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/text-to-voice-agent.git
   cd text-to-voice-agent
   ```

2. **Create a branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Set up development environment**
   ```bash
   # Windows
   install.bat
   
   # Linux/Mac
   chmod +x install.sh
   ./install.sh
   ```

4. **Make your changes**
   - Follow the existing code style
   - Add comments where necessary
   - Update documentation if needed

5. **Test your changes**
   - Ensure backend starts without errors
   - Test the UI functionality
   - Verify audio generation works

6. **Commit your changes**
   ```bash
   git add .
   git commit -m "Add: description of your changes"
   ```

7. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```

8. **Open a Pull Request**
   - Provide clear description of changes
   - Reference any related issues
   - Wait for review

## Code Style

- Follow PEP 8 for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and concise

## Project Structure

```
text-to-voice-agent/
├── backend/        # FastAPI backend
├── frontend/       # Streamlit UI
├── audio/          # Generated audio files
└── venv/           # Virtual environment (not tracked)
```

## Development Tips

1. **Testing locally**
   - Always test with the virtual environment activated
   - Test both with and without LLM enhancement
   - Verify audio playback in browser

2. **Code organization**
   - Backend logic goes in `backend/app.py`
   - Frontend UI in `frontend/ui.py`
   - Keep dependencies minimal

3. **Documentation**
   - Update README.md for user-facing changes
   - Add inline comments for complex logic
   - Update API documentation if endpoints change

## Questions?

Feel free to open an issue for any questions or clarifications!

---

**Thank you for contributing! 🚀**
