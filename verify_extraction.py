from moondream_handler import MoondreamHandler
from PIL import Image, ImageDraw
import time

print("🧪 Verifying Extraction Logic...")

# 1. Initialize Handler
try:
    handler = MoondreamHandler()
    print(f"✓ Handler initialized (Endpoint: {handler.endpoint})")
except Exception as e:
    print(f"❌ Handler init failed: {e}")
    exit(1)

# 2. Test Connection
print("\n🔌 Testing Connection...")
if handler.load_model():
    print("✓ Connected to Station")
else:
    print("❌ Could not connect. Is moondream-station running?")
    exit(1)

# 3. Create Test Image
print("\n🖼️ Creating Test Image...")
img = Image.new('RGB', (200, 100), color=(0, 0, 0))
d = ImageDraw.Draw(img)
d.text((10, 40), "print('Hello')", fill=(255, 255, 255))

# 4. Attempt Extraction
print("\n🔍 Attempting Extraction (timeout=120s)...")
start = time.time()
try:
    result = handler.extract_code(img)
    duration = time.time() - start
    print(f"✓ Extraction finished in {duration:.1f}s")
    print(f"📝 Result: '{result}'")
    
    if "print" in result:
        print("\n✅ SYSTEM IS WORKING CORRECTLY")
    else:
        print("\n⚠️ Extraction ran but returned unexpected result")
        
except Exception as e:
    print(f"\n❌ Extraction Failed: {e}")
