# LLM Development Rules for Enforced Code Quality

## Core Principles (Required Reading for LLM)

- **Plugin Architecture**: All code must be organized as plugins inheriting from `PluginBase`
- **Documentation First**: Always check existing documentation before modifying code 
- **Quality Enforcement**: All code must pass quality checks before being accepted
- **Size Limit**: All source files must be under 400 lines (split into modules if longer)

## Documentation Access

LLM MUST reference these files when developing:
- `/docs/llm_docs/documentation.json`: Structured API documentation (preferred for programmatic access)
- `/docs/llm_docs/documentation.md`: Consolidated markdown documentation (preferred for overall understanding)
- `/docs/llm_docs/uml_diagram.txt`: Text-based architecture diagram (for understanding relationships)

## Code Structure Requirements

1. **Plugin Architecture Implementation**
   - All modules MUST be implemented as plugins inheriting from `PluginBase` class
   - Each plugin MUST be self-contained with minimal dependencies
   - All plugins MUST implement the complete interface defined in `PluginBase`
   - Dependencies MUST be explicitly declared in `get_dependencies()` method
   - Register all plugins using the `@register_plugin` decorator

2. **Documentation Requirements**
   - All code MUST have comprehensive docstrings following Google style (Napoleon)
   - All classes, methods, and functions MUST be documented
   - Document parameters, return values, raised exceptions, and examples
   - Run `python scripts/generate_docs.py` after ANY code changes
   - Documentation will be available in `/docs/llm_docs/` directory
   - Use docstrings as the primary source of documentation

3. **Code Quality Standards**
   - Run `python scripts/quality_check.py` after ANY code changes
   - Fix ALL issues reported by pylint, mypy, and pytest before committing
   - Maintain test coverage above 80%
   - Review generated diagrams to ensure architectural consistency
   - Follow PEP 8 style guidelines
   - **All source code files MUST be less than 400 lines**
   - **When source code grows too large, split it into smaller modules**

## Development Workflow

1. **Before Starting Development**
   - Review existing documentation in `/docs/llm_docs/`
   - Review UML diagrams to understand current architecture
   - Identify appropriate plugin interfaces for new functionality

2. **During Development**
   - Write tests before implementing features
   - Implement features as isolated plugins
   - Document all code as you write it
   - Keep dependencies minimal and explicit

3. **After Development**
   - Run quality checks: `python scripts/quality_check.py`
   - Generate documentation: `python scripts/generate_docs.py`
   - Review generated documentation and UML diagrams
   - Run tests to ensure functionality works as expected
   - Submit for review only when all checks pass
