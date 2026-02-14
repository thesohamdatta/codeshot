"""Explanation generation"""

import config

class Explainer:
    
    @staticmethod
    def explain_code(code: str, language: str, level: str) -> str:
        """
        Generate code explanation template (as per MVP spec)
        In a full version, this would query an LLM.
        """
        level_prompt = config.EXPLANATION_LEVELS.get(level, config.EXPLANATION_LEVELS['beginner'])
        
        # Format the template
        explanation = config.EXPLAIN_PROMPT_TEMPLATE.format(
            language=language or "Unknown",
            level=level_prompt,
            code=code[:1000] + "..." if len(code) > 1000 else code # Truncate for display in template
        )
        
        return explanation
    
    @staticmethod
    def generate_bug_report_template(code: str, language: str) -> str:
        """Generate bug report prompt template"""
        return config.BUG_DETECT_PROMPT.format(code=code)
