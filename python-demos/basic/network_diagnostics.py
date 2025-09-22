#!/usr/bin/env python3
"""
Simple Network Diagnostics - GitHub Copilot Demo
===============================================

A basic network connectivity checker that demonstrates:
- DNS resolution testing
- Simple HTTP requests
- Error handling patterns
- Network limitations in sandboxed environments

Perfect for understanding GitHub Copilot's environment constraints.
"""

import socket
import subprocess
import sys
from typing import List, Dict, Any
import json


def test_dns_resolution(hostnames: List[str]) -> Dict[str, Any]:
    """
    Test DNS resolution for a list of hostnames
    
    Args:
        hostnames: List of hostnames to resolve
        
    Returns:
        Dictionary with resolution results
    """
    print("🔍 Testing DNS Resolution...")
    print("-" * 40)
    
    results = {"successful": [], "failed": []}
    
    for hostname in hostnames:
        try:
            ip_address = socket.gethostbyname(hostname)
            print(f"✅ {hostname} -> {ip_address}")
            results["successful"].append({"hostname": hostname, "ip": ip_address})
        except socket.gaierror as e:
            print(f"❌ {hostname} -> DNS Error: {e}")
            results["failed"].append({"hostname": hostname, "error": str(e)})
        except Exception as e:
            print(f"💥 {hostname} -> Unexpected Error: {e}")
            results["failed"].append({"hostname": hostname, "error": str(e)})
    
    return results


def test_network_tools():
    """Test availability of common network diagnostic tools"""
    print("\n🛠️  Testing Network Tools Availability...")
    print("-" * 40)
    
    tools = ["ping", "nslookup", "dig", "curl", "wget"]
    available_tools = []
    
    for tool in tools:
        try:
            result = subprocess.run(["which", tool], capture_output=True, text=True)
            if result.returncode == 0:
                print(f"✅ {tool} -> {result.stdout.strip()}")
                available_tools.append(tool)
            else:
                print(f"❌ {tool} -> Not available")
        except Exception as e:
            print(f"💥 {tool} -> Error checking: {e}")
    
    return available_tools


def test_basic_connectivity():
    """Test basic connectivity using simple methods"""
    print("\n🌐 Testing Basic Connectivity...")
    print("-" * 40)
    
    # Test local connectivity
    try:
        # Try to connect to localhost
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result = sock.connect_ex(('127.0.0.1', 80))
        sock.close()
        
        if result == 0:
            print("✅ Local connection test passed")
        else:
            print("❌ Local connection test failed")
    except Exception as e:
        print(f"💥 Local connection test error: {e}")
    
    # Test socket creation
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        print("✅ Socket creation successful")
        sock.close()
    except Exception as e:
        print(f"💥 Socket creation failed: {e}")


def get_network_info():
    """Get basic network configuration information"""
    print("\n📡 Network Configuration Info...")
    print("-" * 40)
    
    try:
        hostname = socket.gethostname()
        print(f"🏠 Hostname: {hostname}")
        
        local_ip = socket.gethostbyname(hostname)
        print(f"🔗 Local IP: {local_ip}")
        
    except Exception as e:
        print(f"💥 Error getting network info: {e}")
    
    # Try to get more detailed network info
    try:
        result = subprocess.run(["ip", "route"], capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print(f"🛣️  Routes:\n{result.stdout}")
        else:
            print("❌ Unable to get route information")
    except Exception as e:
        print(f"💥 Error getting routes: {e}")


def main():
    """Main function demonstrating network diagnostics"""
    print("🔧 GitHub Copilot Environment - Network Diagnostics")
    print("=" * 60)
    print("This script tests basic network capabilities and limitations\n")
    
    # Test hostnames that might be accessible
    test_hostnames = [
        "localhost",
        "127.0.0.1",
        "github.com",
        "api.github.com", 
        "www.microsoft.com",
        "pypi.org",
        "www.google.com",
        "stackoverflow.com"
    ]
    
    # Run diagnostics
    dns_results = test_dns_resolution(test_hostnames)
    available_tools = test_network_tools()
    test_basic_connectivity()
    get_network_info()
    
    # Summary
    print("\n📊 SUMMARY")
    print("=" * 60)
    print(f"DNS Resolution Success Rate: {len(dns_results['successful'])}/{len(test_hostnames)} ({len(dns_results['successful'])/len(test_hostnames)*100:.1f}%)")
    print(f"Available Network Tools: {len(available_tools)}")
    print(f"Tools: {', '.join(available_tools) if available_tools else 'None'}")
    
    if dns_results['successful']:
        print("\n✅ ACCESSIBLE HOSTS:")
        for host in dns_results['successful']:
            print(f"   • {host['hostname']} -> {host['ip']}")
    
    if dns_results['failed']:
        print("\n❌ INACCESSIBLE HOSTS:")
        for host in dns_results['failed']:
            print(f"   • {host['hostname']} -> {host['error']}")
    
    print("\n🔍 ENVIRONMENT ANALYSIS:")
    if len(dns_results['failed']) > len(dns_results['successful']):
        print("   • High network restrictions detected")
        print("   • Most external domains are blocked or inaccessible")
        print("   • This appears to be a sandboxed/restricted environment")
    else:
        print("   • Normal network connectivity detected")
    
    # Save results
    summary = {
        "dns_results": dns_results,
        "available_tools": available_tools,
        "environment_type": "restricted" if len(dns_results['failed']) > len(dns_results['successful']) else "normal"
    }
    
    try:
        with open('/home/runner/work/250916CodeUbp/250916CodeUbp/network_diagnostics.json', 'w') as f:
            json.dump(summary, f, indent=2)
        print("   • Detailed results saved to network_diagnostics.json")
    except Exception as e:
        print(f"   • Failed to save results: {e}")


if __name__ == "__main__":
    main()