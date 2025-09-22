# GitHub Copilot Demo Repository - Quick Start Guide

Get up and running with GitHub Copilot demos in just a few minutes!

## ⚡ 5-Minute Quick Start

### 1. Clone and Setup (2 minutes)

```bash
# Clone the repository
git clone https://github.com/elbruno/250916CodeUbp.git
cd 250916CodeUbp

# Setup Python environment
cd python-demos
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Setup .NET environment
cd ../dotnet-demos
dotnet restore
```

### 2. Run Your First Demo (1 minute)

**Python Demo:**
```bash
cd python-demos/basic
python calculator.py
```

**C# Demo:**
```bash
cd dotnet-demos/basic/BasicDemos
dotnet run
```

### 3. Try GitHub Copilot (2 minutes)

Open any demo file in VS Code and:
1. Add a comment: `# TODO: Create a function that calculates fibonacci numbers`
2. Press Enter and start typing: `def fibonacci(`
3. Accept Copilot suggestions with Tab
4. Experiment with different prompts!

## 🎯 Recommended Learning Path

### For Beginners (Day 1-2)
1. **Start here**: [Python Basic Demos](python-demos/basic/README.md)
2. **Then try**: [.NET Basic Demos](dotnet-demos/basic/README.md)
3. **Read**: [Copilot Best Practices](docs/copilot-best-practices.md)

### For Intermediate Users (Day 3-5)
1. **Python Medium**: [API and Data Processing](python-demos/medium/README.md)
2. **C# Medium**: [Web APIs and Databases](dotnet-demos/medium/README.md)
3. **Practice**: Modify existing demos with your own ideas

### For Advanced Users (Week 2+)
1. **Python Advanced**: [ML and Microservices](python-demos/advanced/README.md)
2. **C# Advanced**: [Cloud and Architecture](dotnet-demos/advanced/README.md)
3. **Contribute**: Add your own demo examples

## 🔧 IDE Setup

### VS Code (Recommended)
1. Install GitHub Copilot extension
2. Install GitHub Copilot Chat extension
3. Install Python extension (for Python demos)
4. Install C# extension (for .NET demos)

### Visual Studio
1. Ensure GitHub Copilot is enabled
2. Sign in with your GitHub account
3. Open .NET solution files directly

## 📚 Essential Resources

- **[Best Practices Guide](docs/copilot-best-practices.md)** - How to write effective prompts
- **[Troubleshooting Guide](docs/troubleshooting.md)** - Fix common issues
- **[Main README](README.md)** - Complete repository overview

## 🎲 Try These Challenges

### Beginner Challenges
1. **Calculator Plus**: Add trigonometric functions to the calculator
2. **String Games**: Create a word guessing game using string utilities
3. **Data Fun**: Implement a simple phonebook using data structures

### Intermediate Challenges
1. **Weather App**: Build a weather dashboard using API integration
2. **Blog API**: Create a REST API for a simple blog system
3. **Data Viz**: Make interactive charts from CSV data

### Advanced Challenges
1. **AI Chat**: Build a chatbot using machine learning
2. **Microservice**: Create a complete microservice with monitoring
3. **Cloud App**: Deploy a scalable application to the cloud

## 🤝 Getting Help

- **Issues with setup?** Check [Troubleshooting Guide](docs/troubleshooting.md)
- **Need ideas?** Browse the demo READMEs for inspiration
- **Want to contribute?** Submit a PR with your own demo!

## 🎉 Success Tips

1. **Start Small**: Begin with simple functions, then build complexity
2. **Be Descriptive**: Write clear comments and use meaningful names
3. **Iterate**: Refine prompts if initial suggestions aren't perfect
4. **Practice Daily**: Spend 15-30 minutes daily with Copilot
5. **Experiment**: Try different coding styles and patterns

---

**Ready to code with AI?** Pick a demo and start experimenting! 🚀