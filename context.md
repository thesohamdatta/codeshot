# CODESHOT PROJECT CONTEXT

## IDENTITY

- **Name**: CodeShot
- **Type**: AI-powered code screenshot OCR + explainer
- **Stack**: Python 3.8+, Moondream 2B VLM, Streamlit
- **Environment**: Local-only, offline-capable, zero API costs
- **Build Time**: 2-3 days MVP
- **Developer**: Solo, laptop-only setup

## PROBLEM STATEMENT

Users cannot copy code from:

- Video tutorials (YouTube, Udemy)
- PDF programming books
- Stack Overflow screenshots
- Live coding sessions
- Error message screenshots

**Gap**: Existing OCR tools extract text but don't:

1. Preserve code structure/indentation
2. Detect programming language
3. Explain code logic
4. Find bugs

## SOLUTION

Upload screenshot → Extract code → Detect language → Generate explanation

## CORE CAPABILITIES

### Primary

- OCR extraction (Moondream VLM)
- Indentation preservation
- Language auto-detection
- Copy-to-clipboard
- Basic code explanation

### Secondary (Future)

- Bug detection
- Syntax validation
- Batch processing
- Code improvement suggestions

## TECHNICAL SPECIFICATIONS

### Model

```yaml
Name: Moondream 2B
Size: ~4GB download
RAM: 8GB minimum
Inference: 8-25 seconds/image (CPU)
Context: 2K tokens (Moondream 2), 32K (Moondream 3)
Strengths: OCR, document understanding (88.3 DocVQA)
Weaknesses: Tiny fonts, complex layouts
```

### Architecture

```
User → Upload Image
  ↓
Streamlit UI
  ↓
Moondream Handler → OCR Extraction
  ↓
Code Processor → Format/Clean
  ↓
Display + Copy + Explain
```

### Dependencies

```
torch>=2.0.0
transformers>=4.36.0
streamlit>=1.28.0
pillow>=10.0.0
einops>=0.7.0
timm>=0.9.0
```

## FILE STRUCTURE

```
codeshot/
├── app.py                    # Main UI (Streamlit)
├── moondream_handler.py      # Model inference
├── code_processor.py         # Formatting logic
├── utils.py                  # Helpers
├── config.py                 # Settings
└── requirements.txt          # Dependencies
```

## KEY FUNCTIONS

### moondream_handler.py

```python
load_model()                  # Initialize Moondream (once)
extract_code(image)           # OCR → raw code string
detect_language(image)        # Identify language
query_image(image, prompt)    # Generic VQA
```

### code_processor.py

```python
fix_indentation(code, lang)   # Normalize spacing
clean_ocr_artifacts(code)     # Remove OCR errors
detect_language_from_code()   # Fallback detection
count_lines(code)             # Statistics
```

### utils.py

```python
resize_image(image)           # Optimize size
validate_image(file)          # Check format/size
format_code_for_display()     # Syntax highlighting
```

## CONFIGURATION (config.py)

### Model Settings

```python
MODEL_ID = "vikhyatk/moondream2"
MODEL_REVISION = "2024-08-26"
DEVICE = "cpu"
MAX_IMAGE_SIZE = (1920, 1080)
```

### Prompts

```python
EXTRACT_PROMPT = "Extract all code from this image. Preserve exact formatting, indentation, and line breaks. Output only the code, no explanations."

LANGUAGE_DETECT_PROMPT = "What programming language is this code? Answer with just the language name."

EXPLAIN_PROMPT_TEMPLATE = "This is {language} code. {level}. Explain: 1) Overall purpose 2) Line-by-line 3) Key concepts 4) Issues"
```

### Supported Languages

Python, JavaScript, Java, C++, C#, Go, Rust, Ruby, PHP, TypeScript, HTML, CSS,
SQL, Bash, PowerShell

## USER FLOW

### Happy Path

1. Launch app: `streamlit run app.py`
2. Upload screenshot (PNG/JPG, <10MB)
3. Click "Extract Code" → Wait 10-20s
4. Review extracted code
5. Adjust explanation level (beginner/intermediate/advanced)
6. Click "Explain Code"
7. Copy/download result

### Edge Cases

- **Blurry image**: Show warning, suggest high-res
- **Tiny font**: OCR fails → Display error message
- **Multiple code blocks**: Extract all, separate by newlines
- **Non-code image**: Return "No code detected"
- **Low RAM**: Model fails to load → Show hardware requirements

## LIMITATIONS

### Known Issues

- Inference speed: 8-25 seconds (not real-time)
- Small fonts (<10pt) struggle
- Complex backgrounds reduce accuracy
- No video/stream support (single images only)
- Explanation quality depends on code complexity

### Not Supported

- Real-time camera feed
- Handwritten code
- Code execution/debugging
- Multi-language mixing in single image
- API endpoint hosting (local-only)

## PERFORMANCE BENCHMARKS

### Target Metrics

```yaml
Extraction Accuracy: 80%+ (clean screenshots)
Language Detection: 90%+ accuracy
Indentation Preservation: 95%+ (Python/YAML)
Processing Time: <30 seconds/image
RAM Usage: <8GB during inference
```

### Test Cases

```python
# Must Pass
✓ Python function with proper indentation
✓ JavaScript arrow function
✓ SQL query formatting
✓ HTML tags nested correctly
✓ C++ with special characters

# Should Pass
⚠ Multi-file screenshot (separate extraction)
⚠ Code with comments preserved
⚠ Dark theme screenshots

# Known Failures
✗ Font size <8pt
✗ Handwritten code
✗ Code in video frames (use screenshot instead)
```

## DIFFERENTIATION

### vs Tesseract OCR

- ✓ Better code understanding
- ✓ Language detection
- ✓ Explanation capability
- ✗ Slower inference

### vs Screenshot2Code

- ✓ Offline operation
- ✓ Zero cost
- ✓ Privacy-preserving
- ✗ No GUI-to-code generation

### vs Pieces.app

- ✓ Open-source
- ✓ No account required
- ✓ Explanation feature
- ✗ Less polished UI

## ERROR HANDLING

### Model Loading Fails

```python
Cause: Insufficient RAM or model download incomplete
Fix: Check RAM (8GB min), re-download model
```

### OCR Returns Gibberish

```python
Cause: Low-quality image or unsupported layout
Fix: Increase screenshot resolution, improve contrast
```

### Language Detection Wrong

```python
Cause: Ambiguous syntax or short code snippet
Fix: Manual override option in UI
```

## SECURITY & PRIVACY

- **Data Storage**: None (images processed in-memory only)
- **Network Calls**: Zero (after model download)
- **Logging**: Local only (no telemetry)
- **License**: Apache 2.0 (Moondream 2), check Moondream 3 BSL

## TESTING STRATEGY

### Unit Tests

```python
test_extract_code()           # OCR accuracy
test_detect_language()        # Language classification
test_fix_indentation()        # Formatting logic
test_validate_image()         # Input validation
```

### Integration Tests

```python
test_full_pipeline()          # Upload → Extract → Display
test_model_loading()          # Initialization
test_error_recovery()         # Graceful failures
```

### Manual Tests

- Upload 10 diverse code screenshots
- Verify 8/10 extract correctly
- Check indentation for Python
- Confirm copy button works

## OPTIMIZATION PRIORITIES

### Performance

1. Cache model in memory (load once)
2. Resize large images before processing
3. Use progress bars for user feedback
4. Implement async processing (future)

### Accuracy

1. Image preprocessing (contrast enhancement)
2. Multiple extraction attempts with different prompts
3. Post-processing cleanup (regex filters)
4. User correction feedback loop

### UX

1. Show extraction progress percentage
2. Display code immediately (explanation later)
3. Side-by-side comparison (screenshot vs extracted)
4. Keyboard shortcuts (Ctrl+V to paste screenshot)

## DEPLOYMENT

### Local Development

```bash
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate (Windows)
pip install -r requirements.txt
streamlit run app.py
```

### Production Considerations

- **RAM**: Ensure 8GB+ available
- **Storage**: 5GB for model cache
- **CPU**: Multi-core recommended (4+)
- **OS**: Windows/Linux/Mac compatible

## KNOWN BUGS

```yaml
Issue #1: 
  Description: Indentation lost for tabs (spaces only supported)
  Workaround: Manually adjust spacing
  Priority: Medium

Issue #2:
  Description: Special characters (¥, €, ™) sometimes misread
  Workaround: Manual correction
  Priority: Low

Issue #3:
  Description: First model load takes 60-90 seconds
  Workaround: Show progress message
  Priority: Low (expected behavior)
```

## FUTURE ENHANCEMENTS

### Phase 2 (Week 2-3)

- [ ] Bug detection mode
- [ ] Syntax validation (linter integration)
- [ ] Export to .py/.js/.java files
- [ ] Dark/light theme UI toggle

### Phase 3 (Week 4+)

- [ ] Batch processing (multiple screenshots)
- [ ] Video frame extraction (tutorial screenshots)
- [ ] Local LLM integration (better explanations)
- [ ] Browser extension (right-click screenshot → extract)

### Community Requests

- [ ] Mobile app version
- [ ] Jupyter notebook integration
- [ ] VS Code extension
- [ ] Real-time camera mode

## SUCCESS METRICS

### MVP Launch

- 50 GitHub stars in first month
- 80% extraction accuracy on test set
- <3 critical bugs reported
- Positive user feedback (Reddit/HN)

### V1.0 Goals

- 500+ active users
- 90% extraction accuracy
- Support for 15+ languages
- <20 second processing time

## MAINTENANCE

### Weekly

- Monitor GitHub issues
- Test with new code screenshot examples
- Update documentation

### Monthly

- Check for Moondream model updates
- Benchmark performance improvements
- Review user feedback

### Quarterly

- Major feature releases
- Security audit
- Dependency updates

## CONTACT & SUPPORT

```yaml
GitHub: [repository-url]
Issues: [issues-url]
Discussions: [discussions-url]
License: Apache 2.0
```

---

**Last Updated**: 2025-02-14\
**Version**: 1.0.0-MVP\
**Status**: In Development
