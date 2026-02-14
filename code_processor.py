"""Code formatting and processing utilities"""

import re
from typing import Dict

class CodeProcessor:
    
    @staticmethod
    def fix_indentation(code: str, language: str) -> str:
        """
        Attempt to fix indentation based on language
        
        Args:
            code: Extracted code string
            language: Detected programming language
            
        Returns:
            Code with fixed indentation
        """
        if not code:
            return ""
            
        lines = code.split('\n')
        
        # Simple indentation fix for Python/YAML
        if language and language.lower() in ['python', 'yaml']:
            fixed_lines = []
            for line in lines:
                # Count leading spaces
                stripped = line.lstrip()
                if not stripped:
                    fixed_lines.append('')
                    continue
                
                spaces = len(line) - len(stripped)
                # Normalize to 4-space indentation if it looks roughly indented
                indent_level = spaces // 4
                fixed_lines.append('    ' * indent_level + stripped)
            
            return '\n'.join(fixed_lines)
        
        # For other languages, return as-is
        return code
    
    @staticmethod
    def clean_ocr_artifacts(code: str) -> str:
        """Remove common OCR errors"""
        if not code:
            return ""
            
        # Remove leading/trailing whitespace per line
        lines = [line.rstrip() for line in code.split('\n')]
        
        # Remove multiple consecutive blank lines
        cleaned = []
        prev_blank = False
        for line in lines:
            if line.strip():
                cleaned.append(line)
                prev_blank = False
            elif not prev_blank:
                cleaned.append(line)
                prev_blank = True
        
        return '\n'.join(cleaned)
    
    @staticmethod
    def detect_language_from_code(code: str) -> str:
        """
        Fallback language detection using pattern matching
        
        Returns:
            Best guess programming language
        """
        if not code:
            return "Unknown"
            
        code_lower = code.lower()
        
        # Simple heuristics
        if 'def ' in code or 'import ' in code or 'print(' in code or 'class ' in code and ':' in code:
            return 'Python'
        if 'function ' in code or 'const ' in code or 'let ' in code or 'console.log' in code:
            return 'JavaScript'
        if 'public class' in code or 'System.out' in code:
            return 'Java'
        if '#include' in code or 'std::' in code:
            return 'C++'
        if 'SELECT ' in code.upper() and 'FROM ' in code.upper():
            return 'SQL'
        if '<html' in code_lower or '<div' in code_lower:
            return 'HTML'
        if '{' in code and '}' in code and ':' in code and ';' in code:
             # Very generic, but likely CSS/JS/C-like
             if 'color:' in code or 'margin:' in code:
                 return 'CSS'
        
        return 'Unknown'
    
    @staticmethod
    def count_lines(code: str) -> Dict[str, int]:
        """Count code statistics"""
        if not code:
            return {'total': 0, 'non_empty': 0, 'comments': 0}
            
        lines = code.split('\n')
        comments = 0
        for l in lines:
            s = l.strip()
            if s.startswith(('#', '//', '/*', '*')):
                comments += 1
                
        return {
            'total': len(lines),
            'non_empty': len([l for l in lines if l.strip()]),
            'comments': comments
        }
