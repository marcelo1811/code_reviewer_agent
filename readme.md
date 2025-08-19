# 🤖 Code Reviewer Agent

An intelligent AI-powered code review system that automatically analyzes pull requests and provides comprehensive feedback based on customizable guidelines. Built with LangGraph and OpenAI's GPT models, this agent streamlines the code review process by automatically fetching PR changes and generating detailed review comments.

## ✨ Features

- **Automated PR Analysis**: Fetches pull request changes directly from GitHub
- **AI-Powered Reviews**: Uses GPT-4o-mini for intelligent code analysis
- **Customizable Guidelines**: Define your own code review criteria and standards
- **Structured Output**: Generates organized review reports in Markdown format
- **LangGraph Workflow**: Built with a robust, scalable graph-based architecture
- **GitHub Integration**: Seamlessly integrates with GitHub repositories

## 🏗️ Architecture

The project follows a graph-based workflow architecture using LangGraph:

```
┌─────────────────────┐    ┌─────────────────────┐    ┌─────────────────┐
│ Fetch Code Changes │ -> │   Review Code      │ -> │   Generate      │
│      Node          │    │      Node          │    │    Report       │
└─────────────────────┘    └─────────────────────┘    └─────────────────┘
```

### Core Components

- **`graph.py`**: Main workflow orchestration using LangGraph
- **`nodes/`**: Individual processing nodes for each workflow step
- **`chains/`**: LangChain chains for AI-powered code review
- **`utils/`**: Helper utilities for GitHub API integration
- **`state.py`**: Type definitions for workflow state management

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- GitHub Personal Access Token
- OpenAI API Key

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd code_reviewer_agent
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   Create a `.env` file in the project root:
   ```bash
   GITHUB_TOKEN=your_github_token_here
   OPENAI_API_KEY=your_openai_api_key_here
   REPO_OWNER = "your_github_username"
   ```

### Usage

1. **Basic Usage**
   ```python
   from main import graph
   
   result = graph.invoke({
       "repo_name": "your-repo-name",
       "pr_number": 123
   })
   ```

2. **Run the main script**
   ```bash
   python main.py
   ```

## 📋 Configuration

### Code Review Guidelines

The system uses customizable guidelines for code review. Default guidelines include:

- Functions must start with explanatory comments
- Follow camelCase naming convention
- Function names must start with `potato_`
- No `any` types allowed
- Functions must be private

You can customize these guidelines in `nodes/review_code_node.py`:

```python
code_review_guidelines = """
- every function must start with a comment explaining what it does
- every function must follow camelCase
- every function name must starts with potato_
- should not contain "any" type
- every function must be private
"""
```

## 🔧 Customization

### Adding New Review Criteria

1. Modify the `code_review_guidelines` in `review_code_node.py`
2. Update the system prompt in `code_reviewer_chain.py` if needed
3. The AI will automatically apply your new criteria

### Extending the Workflow

1. Add new nodes to the `nodes/` directory
2. Update the graph in `graph.py`
3. Modify the state schema in `state.py`

## 📊 Output

The system generates comprehensive review reports including:

- **File-level analysis**: Comments organized by file
- **Code hunks**: Specific code sections with feedback
- **Structured feedback**: Organized by review categories
- **Markdown reports**: Human-readable output in `review_report.md`

### Sample Output Structure

```markdown
# filename.py

```diff
@@ -10,7 +10,7 @@
-function potato_doSomething() {
+function potato_doSomething() {
```

### 💬 Comments

- **1.** Function should start with a comment explaining its purpose
- **2.** Function name should follow camelCase convention
```

## 🛠️ Development

### Project Structure

```
code_reviewer_agent/
├── chains/                 # LangChain components
│   └── code_reviewer_chain.py
├── nodes/                  # Workflow nodes
│   ├── fetch_code_changes_node.py
│   └── review_code_node.py
├── utils/                  # Utility functions
│   └── pull_request_fetcher.py
├── constants.py            # Application constants
├── graph.py               # Main workflow graph
├── main.py                # Entry point
├── state.py               # State definitions
└── requirements.txt       # Python dependencies
```

### Key Dependencies

- **LangGraph**: Workflow orchestration
- **LangChain**: AI/LLM integration
- **OpenAI**: GPT-4o-mini model access
- **GitHub API**: Pull request fetching

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📝 License

[Add your license information here]

## 🆘 Support

For issues and questions:
- Create an issue in the repository
- Check the existing documentation
- Review the code examples

## 🔮 Future Enhancements

- [ ] Support for multiple repository providers
- [ ] Integration with CI/CD pipelines
- [ ] Custom review templates
- [ ] Review history and analytics
- [ ] Team collaboration features
- [ ] Automated PR commenting

---

**Built with ❤️ using LangGraph and OpenAI**
