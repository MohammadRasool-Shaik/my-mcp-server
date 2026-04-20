# Quick Reference - Adding Components

## 📋 Checklist for Adding a New Tool

### Step 1: Create Tool File
Create `tools/my_tool.py`:
```python
def my_tool(param: str) -> str:
    """Short description of what the tool does."""
    # Implementation
    return result
```

### Step 2: Export in tools/__init__.py
```python
from .my_tool import my_tool

__all__ = ["fetch_weather", "my_tool"]  # Add to list
```

### Step 3: Register in mcp_init.py
Add to `register_tools()` function:
```python
@mcp.tool()
def my_tool_wrapper(param: str) -> str:
    """Short description."""
    return my_tool(param)
```

---

## 📋 Checklist for Adding a New Resource

### Step 1: Create Resource File
Create `resources/my_resource.py`:
```python
# Resource implementation
RESOURCE_DATA = {...}
```

### Step 2: Export in resources/__init__.py
```python
from .my_resource import RESOURCE_DATA

__all__ = ["RESOURCE_DATA"]
```

### Step 3: Register in mcp_init.py
Add to `register_resources()` function:
```python
@mcp.resource()
def my_resource():
    """Resource description."""
    return RESOURCE_DATA
```

---

## 📋 Checklist for Adding a New Prompt

### Step 1: Create Prompt File
Create `prompts/my_prompt.py`:
```python
def my_prompt():
    """Prompt implementation."""
    return prompt_data
```

### Step 2: Export in prompts/__init__.py
```python
from .my_prompt import my_prompt

__all__ = ["my_prompt"]
```

### Step 3: Register in mcp_init.py
Add to `register_prompts()` function:
```python
@mcp.prompt()
def my_prompt_wrapper():
    """Prompt description."""
    return my_prompt()
```

---

## 🚀 Running Your Server

```bash
# From project root directory
uv run server.py
```

Expected output:
```
================================================================================
MCP SERVER BLUEPRINT
================================================================================
Server Name: My Server
Server Version: 1.0.0
Status: running
Generated At: 2026-04-20T23:08:05.206634
...
[OK] Blueprint saved to server_blueprint.json
INFO:     Started server process [XXXX]
INFO:     Application startup complete.
```

---

## 📊 Useful Commands

### List all Python files in project
```bash
ls *.py tools/*.py resources/*.py prompts/*.py
```

### View current blueprint
```bash
cat server_blueprint.json
```

### Check for syntax errors
```bash
python -m py_compile tools/my_tool.py
```

---

## 📝 File Templates

### Tool Template
```python
"""
Module name - Brief description
"""


def tool_name(param1: str, param2: int) -> str:
    """
    Brief description of tool.
    
    Args:
        param1: Description of param1
        param2: Description of param2
        
    Returns:
        str: Description of return value
    """
    # Implementation
    return result
```

### Resource Template
```python
"""
Module name - Brief description
"""

# Define or fetch resource data
def get_resource_data():
    """Get resource data."""
    return {
        "name": "resource_name",
        "data": []
    }
```

### Prompt Template
```python
"""
Module name - Brief description
"""


def get_prompt():
    """Get prompt text."""
    return {
        "name": "prompt_name",
        "description": "Prompt description",
        "text": "Prompt content here"
    }
```

---

## 🔗 Project Files Quick Links

- `server.py` - Main entry point
- `mcp_init.py` - Registration logic
- `server_blueprint.py` - Metadata & routes
- `tools/__init__.py` - Tool exports
- `tools/fetch_weather.py` - Example tool
- `resources/__init__.py` - Resource exports
- `prompts/__init__.py` - Prompt exports

---

## 💡 Tips

1. **Keep tools pure** - Avoid side effects, dependencies on mcp object
2. **Test independently** - Each tool/resource/prompt should be testable in isolation
3. **Document well** - Add docstrings with Args, Returns, and Raises
4. **Follow naming** - Use snake_case for functions, UPPERCASE for constants
5. **Use type hints** - Always include type annotations for parameters and returns

---

## 🆘 Troubleshooting

**Issue**: Module not found error
- **Solution**: Check that `__init__.py` files exist in each directory and have proper imports

**Issue**: Tool not appearing in blueprint
- **Solution**: Ensure tool is registered in `register_tools()` function in `mcp_init.py`

**Issue**: Port already in use
- **Solution**: Change port in `server.py` or kill existing process

**Issue**: Encoding error on import
- **Solution**: Ensure all .py files are UTF-8 encoded

