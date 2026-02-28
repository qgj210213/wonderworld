"""
配置检查脚本 - 诊断 AI 服务配置状态
"""

import os
import sys
import subprocess
from dotenv import load_dotenv

def print_header(text):
    """打印标题"""
    print("\n" + "=" * 60)
    print(f"  {text}")
    print("=" * 60)

def print_status(item, status, message=""):
    """打印状态"""
    icon = "✅" if status else "❌"
    print(f"{icon} {item}: {message if message else ('正常' if status else '失败')}")

def check_env_file():
    """检查 .env 文件"""
    print_header("1. 检查配置文件")
    
    if os.path.exists('.env'):
        print_status(".env 文件", True, "文件存在")
        load_dotenv()
        return True
    else:
        print_status(".env 文件", False, "文件不存在")
        print("\n💡 请先创建 .env 文件，参考 .env.example")
        return False

def check_ollama():
    """检查 Ollama 配置"""
    print_header("2. 检查 Ollama（本地模型）")
    
    model = os.getenv('OLLAMA_MODEL')
    if not model:
        print_status("Ollama 配置", False, "未在 .env 中配置 OLLAMA_MODEL")
        return False
    
    print_status("配置的模型", True, model)
    
    # 检查 Ollama 是否安装
    try:
        result = subprocess.run(
            ['ollama', '--version'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            version = result.stdout.strip()
            print_status("Ollama 安装", True, version)
        else:
            print_status("Ollama 安装", False, "命令执行失败")
            return False
    except FileNotFoundError:
        print_status("Ollama 安装", False, "未安装 Ollama")
        print("\n💡 请访问 https://ollama.ai/ 下载安装")
        return False
    except Exception as e:
        print_status("Ollama 检查", False, str(e))
        return False
    
    # 检查 Ollama 服务是否运行
    try:
        import requests
        response = requests.get('http://localhost:11434/api/tags', timeout=3)
        if response.status_code == 200:
            print_status("Ollama 服务", True, "正在运行")
        else:
            print_status("Ollama 服务", False, f"状态码: {response.status_code}")
            print("\n💡 请运行: ollama serve")
            return False
    except ImportError:
        print_status("requests 库", False, "未安装")
        print("\n💡 请运行: pip install requests")
        return False
    except Exception as e:
        print_status("Ollama 服务", False, "无法连接")
        print(f"   错误: {str(e)}")
        print("\n💡 请确保 Ollama 正在运行，或运行: ollama serve")
        return False
    
    # 检查模型是否已下载
    try:
        result = subprocess.run(
            ['ollama', 'list'],
            capture_output=True,
            text=True,
            timeout=5
        )
        if model in result.stdout:
            print_status("模型已下载", True, model)
            return True
        else:
            print_status("模型已下载", False, f"{model} 未找到")
            print(f"\n💡 请运行: ollama pull {model}")
            return False
    except Exception as e:
        print_status("模型检查", False, str(e))
        return False

def check_groq():
    """检查 Groq 配置"""
    print_header("3. 检查 Groq（在线API）")
    
    api_key = os.getenv('GROQ_API_KEY')
    if not api_key:
        print_status("Groq 配置", False, "未配置 GROQ_API_KEY")
        return False
    
    if api_key.startswith('gsk_'):
        print_status("API Key 格式", True, f"已配置 (gsk_...{api_key[-4:]})")
    else:
        print_status("API Key 格式", False, "格式不正确，应以 gsk_ 开头")
        return False
    
    model = os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')
    print_status("配置的模型", True, model)
    
    # 测试 API 连接
    try:
        import requests
        headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
        response = requests.get(
            'https://api.groq.com/openai/v1/models',
            headers=headers,
            timeout=10
        )
        if response.status_code == 200:
            print_status("API 连接", True, "连接成功")
            return True
        elif response.status_code == 401:
            print_status("API 连接", False, "API Key 无效")
            return False
        else:
            print_status("API 连接", False, f"状态码: {response.status_code}")
            return False
    except ImportError:
        print_status("requests 库", False, "未安装")
        return False
    except Exception as e:
        print_status("API 连接", False, str(e))
        print("\n💡 请检查网络连接")
        return False

def check_gemini():
    """检查 Google Gemini 配置"""
    print_header("4. 检查 Google Gemini（在线API）")
    
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key:
        print_status("Gemini 配置", False, "未配置 GOOGLE_API_KEY")
        return False
    
    if api_key.startswith('AIza'):
        print_status("API Key 格式", True, f"已配置 (AIza...{api_key[-4:]})")
    else:
        print_status("API Key 格式", False, "格式可能不正确，应以 AIza 开头")
    
    model = os.getenv('GEMINI_MODEL', 'gemini-pro')
    print_status("配置的模型", True, model)
    
    # 测试 API 连接
    try:
        import requests
        url = f'https://generativelanguage.googleapis.com/v1/models?key={api_key}'
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            print_status("API 连接", True, "连接成功")
            return True
        elif response.status_code == 400:
            print_status("API 连接", False, "API Key 无效")
            return False
        else:
            print_status("API 连接", False, f"状态码: {response.status_code}")
            return False
    except ImportError:
        print_status("requests 库", False, "未安装")
        return False
    except Exception as e:
        print_status("API 连接", False, str(e))
        return False

def check_openai():
    """检查 OpenAI 配置"""
    print_header("5. 检查 OpenAI（付费API）")
    
    api_key = os.getenv('OPENAI_API_KEY')
    if not api_key or api_key == 'your_openai_api_key_here':
        print_status("OpenAI 配置", False, "未配置有效的 OPENAI_API_KEY")
        return False
    
    if api_key.startswith('sk-'):
        print_status("API Key 格式", True, f"已配置 (sk-...{api_key[-4:]})")
    else:
        print_status("API Key 格式", False, "格式不正确，应以 sk- 开头")
        return False
    
    model = os.getenv('OPENAI_MODEL_NAME', 'gpt-4o-mini')
    print_status("配置的模型", True, model)
    
    return True

def check_dependencies():
    """检查依赖包"""
    print_header("6. 检查 Python 依赖")
    
    required_packages = {
        'crewai': 'CrewAI 框架',
        'python-dotenv': '环境变量加载',
        'litellm': 'LLM 统一接口',
        'requests': 'HTTP 请求'
    }
    
    all_installed = True
    for package, description in required_packages.items():
        try:
            __import__(package.replace('-', '_'))
            print_status(description, True, f"{package} 已安装")
        except ImportError:
            print_status(description, False, f"{package} 未安装")
            all_installed = False
    
    if not all_installed:
        print("\n💡 请运行: pip install -r requirements.txt")
    
    return all_installed

def check_network():
    """检查网络连接"""
    print_header("7. 检查网络连接")
    
    try:
        import requests
        sites = [
            ('Google', 'https://www.google.com'),
            ('Groq API', 'https://api.groq.com'),
            ('OpenAI API', 'https://api.openai.com')
        ]
        
        for name, url in sites:
            try:
                response = requests.get(url, timeout=5)
                print_status(f"{name}", True, f"可访问 ({response.status_code})")
            except:
                print_status(f"{name}", False, "无法访问")
        
        return True
    except ImportError:
        print_status("网络检查", False, "requests 库未安装")
        return False

def main():
    """主函数"""
    print("\n" + "🔍 " * 20)
    print("  CrewAI 配置诊断工具")
    print("🔍 " * 20)
    
    # 检查 .env 文件
    if not check_env_file():
        return
    
    # 检查依赖
    check_dependencies()
    
    # 检查各个服务
    ollama_ok = check_ollama()
    groq_ok = check_groq()
    gemini_ok = check_gemini()
    openai_ok = check_openai()
    
    # 检查网络
    check_network()
    
    # 总结
    print_header("诊断总结")
    
    available_services = []
    if ollama_ok:
        available_services.append("✅ Ollama (推荐)")
    if groq_ok:
        available_services.append("✅ Groq")
    if gemini_ok:
        available_services.append("✅ Google Gemini")
    if openai_ok:
        available_services.append("✅ OpenAI")
    
    if available_services:
        print("\n可用的 AI 服务：")
        for service in available_services:
            print(f"  {service}")
        print("\n🎉 配置正常，可以开始使用！")
        print("\n运行示例：")
        print("  python examples\\simple_example.py")
        print("  python main.py")
    else:
        print("\n❌ 没有可用的 AI 服务")
        print("\n💡 建议：")
        print("  1. 安装 Ollama（最简单，完全免费）")
        print("     访问: https://ollama.ai/")
        print("  2. 或注册 Groq 免费 API")
        print("     访问: https://console.groq.com/")

if __name__ == "__main__":
    main()