"""
Quick script to run the User Interface
"""
import subprocess
import sys
from pathlib import Path

# Get project root
project_root = Path(__file__).parent.parent
app_path = project_root / "app" / "ui" / "streamlit_user_app.py"

print("=" * 70)
print("🔮 Đang khởi chạy Thần Số Học AI - User Interface")
print("=" * 70)
print("📱 Giao diện đẹp và đơn giản cho người dùng")
print(f"📍 Path: {app_path}")
print("=" * 70)

# Run streamlit
try:
    subprocess.run([
        sys.executable, "-m", "streamlit", "run", str(app_path),
        "--server.headless", "true"
    ])
except KeyboardInterrupt:
    print("\n👋 Tạm biệt!")



