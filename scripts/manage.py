#!/usr/bin/env python3
"""
CLI Tool - Quản lý API Keys và Models từ terminal
Usage: python manage.py [command] [options]
"""
import argparse
import sys
from pathlib import Path


# Add project root (chứa src/) vào sys.path để import src thành công
PROJECT_ROOT = Path(__file__).parent.parent.resolve()
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.llm.api_key_manager import APIKeyManager
from src.llm.model_manager import ModelManager


class NumerologyCLI:
    """CLI Manager cho Numerology Chatbot"""
    
    def __init__(self):
        self.key_manager = APIKeyManager()
        self.model_manager = ModelManager(self.key_manager)
    
    def list_keys(self, provider=None):
        """Liệt kê API keys"""
        if provider:
            providers = [provider]
        else:
            providers = ['openai', 'gemini', 'groq', 'deepseek']
        
        print("\n" + "=" * 70)
        print("🔑 API KEYS")
        print("=" * 70)
        
        for prov in providers:
            keys = self.key_manager.get_all_keys(prov)
            status = "🟢" if self.key_manager.keys[prov]['enabled'] else "🔴"
            current_idx = self.key_manager.keys[prov]['current_index']
            
            print(f"\n{status} {prov.upper()}")
            print("-" * 70)
            
            if not keys:
                print("  ⚠️  Chưa có API key nào")
            else:
                for idx, masked_key in enumerate(keys):
                    marker = "→" if idx == current_idx else " "
                    print(f"  {marker} [{idx}] {masked_key}")
        
        print("\n" + "=" * 70 + "\n")
    
    def add_key(self, provider, key):
        """Thêm API key"""
        result = self.key_manager.add_key(provider, key)
        print(f"\n{result}\n")
    
    def remove_key(self, provider, index):
        """Xóa API key"""
        result = self.key_manager.remove_key(provider, index)
        print(f"\n{result}\n")
    
    def rotate_key(self, provider):
        """Rotate sang key tiếp theo"""
        self.key_manager.rotate_key(provider)
        print(f"\n✅ Đã rotate key cho {provider}\n")
        self.list_keys(provider)
    
    def toggle_provider(self, provider):
        """Bật/tắt provider"""
        self.key_manager.toggle_provider(provider)
        status = "bật" if self.key_manager.keys[provider]['enabled'] else "tắt"
        print(f"\n✅ Đã {status} {provider}\n")
    
    def status(self):
        """Hiển thị trạng thái tổng quan"""
        print("\n" + "=" * 70)
        print("📊 TRẠNG THÁI HỆ THỐNG")
        print("=" * 70)
        
        # API Keys status
        key_status = self.key_manager.get_status()
        print("\n🔑 API Keys:")
        for provider, info in key_status.items():
            status_icon = "🟢" if info['enabled'] else "🔴"
            print(f"  {status_icon} {provider:12} - {info['total_keys']} keys, "
                  f"đang dùng: #{info['current_index']}")
        
        # Current model
        print("\n🤖 Model hiện tại:")
        model_info = self.model_manager.get_current_info()
        print(f"  Provider: {model_info['provider']}")
        print(f"  Model: {model_info['model']}")
        print(f"  Temperature: {model_info.get('temperature', 0.7)}")
        print(f"  Status: {model_info['status']}")
        
        # Available providers
        available = self.key_manager.get_available_providers()
        print(f"\n✅ Providers khả dụng: {', '.join(available)}")
        
        print("\n" + "=" * 70 + "\n")
    
    def switch_model(self, provider, model=None):
        """Chuyển sang model khác"""
        result = self.model_manager.switch_provider(provider, model)
        print(f"\n{result}\n")
        self.status()
    
    def list_models(self, provider):
        """Liệt kê models của provider"""
        models = self.model_manager.get_available_models(provider)
        
        print(f"\n📋 Models của {provider.upper()}:")
        print("-" * 70)
        for model in models:
            print(f"  • {model}")
        print()
    
    def test_connection(self, provider=None):
        """Test kết nối với provider"""
        if not provider:
            provider = self.model_manager.current_provider
        
        print(f"\n🔌 Đang test kết nối với {provider}...\n")
        
        try:
            from langchain.schema import HumanMessage
            
            # Tạo model tạm
            test_model = self.model_manager._create_model(provider)
            
            # Test message
            response = test_model.invoke([
                HumanMessage(content="Hello! Respond with 'OK' if you can read this.")
            ])
            
            print(f"✅ Kết nối thành công!")
            print(f"📝 Response: {response.content}\n")
            
        except Exception as e:
            print(f"❌ Lỗi kết nối: {str(e)}\n")
    
    def interactive_mode(self):
        """Chế độ interactive"""
        print("\n" + "=" * 70)
        print("🔮 NUMEROLOGY CHATBOT - INTERACTIVE MODE")
        print("=" * 70)
        print("\nCommands: status, list, add, remove, switch, test, quit")
        print()
        
        while True:
            try:
                cmd = input(">>> ").strip().lower()
                
                if cmd == 'quit' or cmd == 'exit':
                    print("\n👋 Bye!\n")
                    break
                
                elif cmd == 'status':
                    self.status()
                
                elif cmd == 'list':
                    self.list_keys()
                
                elif cmd.startswith('add'):
                    parts = cmd.split()
                    if len(parts) >= 3:
                        provider = parts[1]
                        key = parts[2]
                        self.add_key(provider, key)
                    else:
                        print("Usage: add <provider> <api_key>")
                
                elif cmd.startswith('switch'):
                    parts = cmd.split()
                    if len(parts) >= 2:
                        provider = parts[1]
                        model = parts[2] if len(parts) >= 3 else None
                        self.switch_model(provider, model)
                    else:
                        print("Usage: switch <provider> [model]")
                
                elif cmd.startswith('test'):
                    parts = cmd.split()
                    provider = parts[1] if len(parts) >= 2 else None
                    self.test_connection(provider)
                
                elif cmd == 'help':
                    print("\nAvailable commands:")
                    print("  status              - Hiển thị trạng thái")
                    print("  list                - Liệt kê API keys")
                    print("  add <prov> <key>    - Thêm API key")
                    print("  remove <prov> <idx> - Xóa API key")
                    print("  switch <prov> [mod] - Chuyển provider/model")
                    print("  test [provider]     - Test kết nối")
                    print("  help                - Hiển thị hướng dẫn")
                    print("  quit                - Thoát\n")
                
                else:
                    print("Unknown command. Type 'help' for available commands.\n")
            
            except KeyboardInterrupt:
                print("\n\n👋 Bye!\n")
                break
            except Exception as e:
                print(f"❌ Error: {str(e)}\n")


def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description='🔮 Numerology Chatbot CLI Manager',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Hiển thị trạng thái
  python manage.py status
  
  # Liệt kê API keys
  python manage.py list
  python manage.py list --provider gemini
  
  # Thêm API key
  python manage.py add gemini YOUR_API_KEY
  
  # Xóa API key
  python manage.py remove gemini 0
  
  # Rotate key
  python manage.py rotate gemini
  
  # Chuyển model
  python manage.py switch gemini
  python manage.py switch groq mixtral-8x7b-32768
  
  # Test kết nối
  python manage.py test
  python manage.py test gemini
  
  # Chế độ interactive
  python manage.py interactive
        """
    )
    
    parser.add_argument('command', 
                       choices=['status', 'list', 'add', 'remove', 'rotate', 
                               'switch', 'test', 'models', 'interactive'],
                       help='Command to execute')
    
    parser.add_argument('args', nargs='*', help='Command arguments')
    
    parser.add_argument('--provider', '-p', help='Provider name')
    parser.add_argument('--model', '-m', help='Model name')
    parser.add_argument('--index', '-i', type=int, help='Key index')
    
    args = parser.parse_args()
    
    cli = NumerologyCLI()
    
    try:
        # Execute command
        if args.command == 'status':
            cli.status()
        
        elif args.command == 'list':
            cli.list_keys(args.provider)
        
        elif args.command == 'add':
            if len(args.args) >= 2:
                provider = args.args[0]
                key = args.args[1]
                cli.add_key(provider, key)
            elif args.provider and len(args.args) >= 1:
                cli.add_key(args.provider, args.args[0])
            else:
                print("❌ Usage: manage.py add <provider> <api_key>")
                sys.exit(1)
        
        elif args.command == 'remove':
            if len(args.args) >= 2:
                provider = args.args[0]
                index = int(args.args[1])
                cli.remove_key(provider, index)
            elif args.provider and args.index is not None:
                cli.remove_key(args.provider, args.index)
            else:
                print("❌ Usage: manage.py remove <provider> <index>")
                sys.exit(1)
        
        elif args.command == 'rotate':
            provider = args.args[0] if args.args else args.provider
            if not provider:
                print("❌ Usage: manage.py rotate <provider>")
                sys.exit(1)
            cli.rotate_key(provider)
        
        elif args.command == 'switch':
            if args.args:
                provider = args.args[0]
                model = args.args[1] if len(args.args) > 1 else None
            else:
                provider = args.provider
                model = args.model
            
            if not provider:
                print("❌ Usage: manage.py switch <provider> [model]")
                sys.exit(1)
            
            cli.switch_model(provider, model)
        
        elif args.command == 'test':
            provider = args.args[0] if args.args else args.provider
            cli.test_connection(provider)
        
        elif args.command == 'models':
            provider = args.args[0] if args.args else args.provider
            if not provider:
                print("❌ Usage: manage.py models <provider>")
                sys.exit(1)
            cli.list_models(provider)
        
        elif args.command == 'interactive':
            cli.interactive_mode()
    
    except Exception as e:
        print(f"\n❌ Error: {str(e)}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()