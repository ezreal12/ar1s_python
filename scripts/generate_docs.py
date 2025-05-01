#!/usr/bin/env python3
"""
Documentation generation script.

This script generates documentation using Sphinx and Pyreverse.
It should be run after any code changes and before committing new code.
The script now also generates:
1. Consolidated Markdown documentation
2. JSON documentation for LLM consumption
3. Text-based UML representation
"""
import json
import os
import subprocess
import sys
from typing import Dict, List, Any, Optional, Union
from pathlib import Path
import importlib
import inspect
import re
import shutil


def get_module_info(module_path: str) -> Dict[str, Any]:
    """
    Extract documentation information from a module.
    
    Args:
        module_path: The import path of the module
        
    Returns:
        Dict containing module documentation information
    """
    try:
        # Convert path format to import format
        import_path = module_path.replace('/', '.').replace('.py', '')
        if import_path.startswith('.'):
            import_path = import_path[1:]
        
        # Import the module
        module = importlib.import_module(import_path)
        
        module_info = {
            'name': module.__name__,
            'doc': inspect.getdoc(module) or '',
            'classes': {},
            'functions': {},
            'file_path': inspect.getfile(module)
        }
        
        # Get classes and functions
        for name, obj in inspect.getmembers(module):
            # Skip private members
            if name.startswith('_'):
                continue
                
            # Classes
            if inspect.isclass(obj) and obj.__module__ == module.__name__:
                class_info = {
                    'name': name,
                    'doc': inspect.getdoc(obj) or '',
                    'methods': {},
                    'attributes': {}
                }
                
                # Get methods and attributes
                for method_name, method_obj in inspect.getmembers(obj):
                    if method_name.startswith('_') and method_name != '__init__':
                        continue
                        
                    if inspect.isfunction(method_obj) and method_obj.__module__ == module.__name__:
                        method_info = {
                            'name': method_name,
                            'doc': inspect.getdoc(method_obj) or '',
                            'signature': str(inspect.signature(method_obj))
                        }
                        class_info['methods'][method_name] = method_info
                        
                module_info['classes'][name] = class_info
                
            # Functions
            elif inspect.isfunction(obj) and obj.__module__ == module.__name__:
                function_info = {
                    'name': name,
                    'doc': inspect.getdoc(obj) or '',
                    'signature': str(inspect.signature(obj))
                }
                module_info['functions'][name] = function_info
                
        return module_info
    except (ImportError, AttributeError, TypeError) as e:
        return {
            'name': module_path,
            'doc': f'Error extracting module info: {str(e)}',
            'classes': {},
            'functions': {},
            'file_path': ''
        }


def generate_json_docs(source_dir: str, output_file: str) -> None:
    """
    Generate JSON documentation for all modules in the source directory.
    
    Args:
        source_dir: Source directory to document
        output_file: Output JSON file path
    """
    print(f"Generating JSON documentation for {source_dir}...")
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    # Find all Python files
    python_files = []
    for root, _, files in os.walk(source_dir):
        for file in files:
            if file.endswith('.py'):
                rel_path = os.path.relpath(os.path.join(root, file), os.path.dirname(source_dir))
                python_files.append(rel_path)
    
    # Extract documentation from each module
    documentation = {'modules': {}}
    for file_path in python_files:
        module_path = file_path
        module_info = get_module_info(module_path)
        module_name = module_info['name']
        documentation['modules'][module_name] = module_info
    
    # Add project metadata
    documentation['project'] = {
        'name': 'LLM Dev Environment',
        'version': '0.1.0',
        'description': 'LLM-driven development environment with enforced rules',
    }
    
    # Write documentation to JSON file
    with open(output_file, 'w') as f:
        json.dump(documentation, f, indent=2)
    
    print(f"JSON documentation generated at {output_file}")


def generate_markdown_docs(source_dir: str, output_file: str) -> None:
    """
    Generate consolidated Markdown documentation for all modules.
    
    Args:
        source_dir: Source directory to document
        output_file: Output Markdown file path
    """
    print(f"Generating Markdown documentation for {source_dir}...")
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    # Find all Python files
    python_files = []
    for root, _, files in os.walk(source_dir):
        for file in files:
            if file.endswith('.py'):
                rel_path = os.path.relpath(os.path.join(root, file), os.path.dirname(source_dir))
                python_files.append(rel_path)
    
    # Start building the markdown content
    markdown_content = "# LLM Dev Environment Documentation\n\n"
    markdown_content += "## Table of Contents\n\n"
    
    # Add table of contents
    for file_path in sorted(python_files):
        module_name = file_path.replace('/', '.').replace('.py', '')
        if module_name.startswith('.'):
            module_name = module_name[1:]
        markdown_content += f"- [{module_name}](#{module_name.replace('.', '-')})\n"
    
    markdown_content += "\n## Modules\n\n"
    
    # Process each module
    for file_path in sorted(python_files):
        module_info = get_module_info(file_path)
        module_name = module_info['name']
        
        markdown_content += f"### {module_name}\n\n"
        
        if module_info['doc']:
            markdown_content += f"{module_info['doc']}\n\n"
        
        # Add classes
        if module_info['classes']:
            markdown_content += "#### Classes\n\n"
            
            for class_name, class_info in sorted(module_info['classes'].items()):
                markdown_content += f"##### `{class_name}`\n\n"
                
                if class_info['doc']:
                    markdown_content += f"{class_info['doc']}\n\n"
                
                # Add methods
                if class_info['methods']:
                    markdown_content += "**Methods:**\n\n"
                    
                    for method_name, method_info in sorted(class_info['methods'].items()):
                        markdown_content += f"- `{method_name}{method_info['signature']}`\n"
                        if method_info['doc']:
                            # Indent all lines of the docstring
                            indented_doc = '\n  '.join(method_info['doc'].split('\n'))
                            markdown_content += f"  {indented_doc}\n\n"
                        else:
                            markdown_content += "\n"
                
                markdown_content += "\n"
        
        # Add functions
        if module_info['functions']:
            markdown_content += "#### Functions\n\n"
            
            for func_name, func_info in sorted(module_info['functions'].items()):
                markdown_content += f"##### `{func_name}{func_info['signature']}`\n\n"
                
                if func_info['doc']:
                    markdown_content += f"{func_info['doc']}\n\n"
            
        markdown_content += "\n---\n\n"
    
    # Write to file
    with open(output_file, 'w') as f:
        f.write(markdown_content)
    
    print(f"Markdown documentation generated at {output_file}")


def generate_text_uml(source_dir: str, output_file: str) -> None:
    """
    Generate text-based UML representation.
    
    Args:
        source_dir: Source directory to document
        output_file: Output text file path
    """
    print(f"Generating text-based UML for {source_dir}...")
    
    # Create output directory if it doesn't exist
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    # Find all Python files
    python_files = []
    for root, _, files in os.walk(source_dir):
        for file in files:
            if file.endswith('.py'):
                rel_path = os.path.join(root, file)
                python_files.append(rel_path)
    
    # Start building the text UML content
    uml_content = "# Text-based UML Diagram\n\n"
    
    # Class diagram section
    uml_content += "## Class Diagram\n\n"
    uml_content += "```\n"
    
    # Extract module information using previous functions
    modules_info = {}
    for file_path in python_files:
        module_path = os.path.relpath(file_path, os.path.dirname(source_dir))
        module_info = get_module_info(module_path)
        module_name = module_info['name']
        modules_info[module_name] = module_info
    
    # Process classes and relationships
    classes = {}
    inheritance = []
    composition = []
    associations = []
    
    # First pass: gather basic class information
    for module_name, module_info in modules_info.items():
        for class_name, class_info in module_info['classes'].items():
            classes[class_name] = {
                'module': module_name,
                'doc': class_info['doc'],
                'methods': [],
                'attributes': [],
                'interfaces': []
            }
            
            # Add methods
            for method_name, method_info in class_info['methods'].items():
                signature = method_info['signature']
                classes[class_name]['methods'].append({
                    'name': method_name,
                    'signature': signature,
                    'doc': method_info['doc']
                })
    
    # Second pass: find inheritance and relationships through code analysis
    for file_path in python_files:
        try:
            with open(file_path, 'r') as f:
                content = f.read()
            
            # Find class definitions and inheritance
            class_matches = re.finditer(r'class\s+(\w+)(?:\((.*?)\))?:', content)
            for match in class_matches:
                class_name = match.group(1)
                parent_classes = match.group(2)
                
                if class_name not in classes:
                    continue
                    
                # Find inheritance relationships
                if parent_classes:
                    for parent in parent_classes.split(','):
                        parent = parent.strip()
                        if parent and not parent.startswith('_'):
                            inheritance.append((class_name, parent))
            
            # Find attributes through instance variable assignments
            for class_name in classes:
                # Find potential attributes through self.x = y pattern
                attr_pattern = fr'self\.(\w+)\s*='
                attr_matches = re.findall(attr_pattern, content)
                for attr_name in attr_matches:
                    if attr_name and not attr_name.startswith('_'):
                        if attr_name not in [a['name'] for a in classes[class_name]['attributes']]:
                            classes[class_name]['attributes'].append({
                                'name': attr_name,
                                'type': 'unknown'  # Type information would need more advanced parsing
                            })
                
                # Find composition through imports and variable usage
                # This is a simplistic approach and doesn't catch all cases
                for other_class in classes.keys():
                    if other_class != class_name and re.search(fr'self\.\w+\s*=\s*{other_class}\(', content):
                        composition.append((class_name, other_class))
                    elif other_class != class_name and re.search(fr'{other_class}\.\w+', content):
                        associations.append((class_name, other_class))
        except Exception as e:
            print(f"Error analyzing {file_path}: {e}")
    
    # Generate ASCII class diagram
    for class_name, class_info in sorted(classes.items()):
        uml_content += f"+{'=' * (len(class_name) + 2)}+\n"
        uml_content += f"| {class_name} |\n"
        uml_content += f"+{'=' * (len(class_name) + 2)}+\n"
        
        # Class documentation summary (first line only)
        doc_summary = class_info['doc'].split('\n')[0] if class_info['doc'] else ''
        if doc_summary:
            if len(doc_summary) > 60:
                doc_summary = doc_summary[:57] + '...'
            uml_content += f"| {doc_summary.ljust(len(class_name) + 2)} |\n"
            uml_content += f"+{'-' * (len(class_name) + 2)}+\n"
        
        # Attributes
        if class_info['attributes']:
            for attr in class_info['attributes']:
                attr_text = f"{attr['name']}: {attr['type']}"
                uml_content += f"| {attr_text.ljust(len(class_name) + 2)} |\n"
            uml_content += f"+{'-' * (len(class_name) + 2)}+\n"
        
        # Methods
        for method in sorted(class_info['methods'], key=lambda x: x['name']):
            method_text = f"{method['name']}()"
            uml_content += f"| {method_text.ljust(len(class_name) + 2)} |\n"
        
        uml_content += f"+{'=' * (len(class_name) + 2)}+\n\n"
    
    # Add inheritance relationships
    if inheritance:
        uml_content += "\n## Inheritance Relationships\n\n"
        for child, parent in sorted(inheritance):
            uml_content += f"{child} --|> {parent}\n"
    
    # Add composition relationships
    if composition:
        uml_content += "\n## Composition Relationships\n\n"
        for container, component in sorted(composition):
            uml_content += f"{container} o-- {component}\n"
    
    # Add association relationships
    if associations:
        uml_content += "\n## Association Relationships\n\n"
        for class1, class2 in sorted(associations):
            uml_content += f"{class1} --> {class2}\n"
    
    uml_content += "```\n\n"
    
    # Package diagram section
    uml_content += "## Package Diagram\n\n"
    uml_content += "```\n"
    
    # Get all unique packages
    packages = set()
    package_classes = {}
    
    for class_name, class_info in classes.items():
        module_name = class_info['module']
        package_path = ".".join(module_name.split(".")[:-1])
        if package_path:
            packages.add(package_path)
            if package_path not in package_classes:
                package_classes[package_path] = []
            package_classes[package_path].append(class_name)
    
    # Generate package boxes
    for package in sorted(packages):
        uml_content += f"+{'=' * (len(package) + 2)}+\n"
        uml_content += f"| {package} |\n"
        uml_content += f"+{'=' * (len(package) + 2)}+\n"
        
        if package in package_classes:
            for class_name in sorted(package_classes[package]):
                uml_content += f"| {class_name.ljust(len(package) + 2)} |\n"
        
        uml_content += f"+{'=' * (len(package) + 2)}+\n\n"
    
    # Add package dependencies
    package_dependencies = set()
    for src_class, dst_class in inheritance + composition + associations:
        src_package = ".".join(classes[src_class]['module'].split(".")[:-1]) if src_class in classes else ""
        dst_package = ".".join(classes[dst_class]['module'].split(".")[:-1]) if dst_class in classes else ""
        
        if src_package and dst_package and src_package != dst_package:
            package_dependencies.add((src_package, dst_package))
    
    if package_dependencies:
        uml_content += "\n## Package Dependencies\n\n"
        for src, dst in sorted(package_dependencies):
            uml_content += f"{src} --> {dst}\n"
    
    uml_content += "```\n"
    
    # Write to file
    with open(output_file, 'w') as f:
        f.write(uml_content)
    
    print(f"Text-based UML generated at {output_file}")


def generate_sphinx_docs():
    """Generate Sphinx documentation."""
    print("Generating Sphinx documentation...")
    
    # Create Sphinx doc directories if they don't exist
    os.makedirs("docs/_build", exist_ok=True)
    os.makedirs("docs/_static", exist_ok=True)
    os.makedirs("docs/_templates", exist_ok=True)
    
    # Create index.rst if it doesn't exist
    if not os.path.exists("docs/index.rst"):
        with open("docs/index.rst", "w") as f:
            f.write("""
LLM Development Environment Documentation
==========================================

.. toctree::
   :maxdepth: 2
   :caption: Contents:

   modules
   
Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
""")
    
    # Generate API documentation
    subprocess.run(["sphinx-apidoc", "-o", "docs", "src", "--force", "--separate"], check=True)
    
    # Build HTML documentation
    os.chdir("docs")
    subprocess.run(["sphinx-build", "-b", "html", ".", "_build/html"], check=True)
    os.chdir("..")
    
    print("Sphinx documentation generated in docs/_build/html")


def generate_uml_diagrams():
    """Generate UML diagrams using pyreverse."""
    print("Generating UML diagrams...")
    
    # Create diagrams directory if it doesn't exist
    os.makedirs("docs/diagrams", exist_ok=True)
    
    # Generate UML diagrams
    subprocess.run([
        "pyreverse", 
        "-o", "png", 
        "-d", "docs/diagrams", 
        "-p", "llm_dev_environment", 
        "src"
    ], check=True)
    
    print("UML diagrams generated in docs/diagrams")


def main():
    """Main function to generate all documentation."""
    try:
        # Generate standard Sphinx docs
        generate_sphinx_docs()
        generate_uml_diagrams()
        
        # Generate LLM-friendly documentation formats
        generate_json_docs("src", "docs/llm_docs/documentation.json")
        generate_markdown_docs("src", "docs/llm_docs/documentation.md")
        generate_text_uml("src", "docs/llm_docs/uml_diagram.txt")
        
        print("Documentation generation completed successfully!")
        return 0
    except subprocess.CalledProcessError as e:
        print(f"Error generating documentation: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    # Create LLM docs directory
    os.makedirs("docs/llm_docs", exist_ok=True)
    sys.exit(main())
