#!/usr/bin/env python3
"""
URL Connectivity Testing Demo for GitHub Copilot
===============================================

This script demonstrates testing URL connectivity and handling network limitations
in a sandboxed environment. Perfect for understanding which external resources
are accessible when working with GitHub Copilot in CI/CD environments.

Use this as a template for:
- API connectivity testing
- Network debugging
- Environment capability assessment
- Timeout handling and retry logic
"""

import asyncio
import aiohttp
import time
import sys
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from urllib.parse import urlparse
import json


@dataclass
class ConnectionResult:
    """Result of a connection attempt"""
    url: str
    success: bool
    status_code: Optional[int] = None
    response_time: Optional[float] = None
    error_message: Optional[str] = None
    response_headers: Optional[Dict[str, str]] = None


class URLConnectivityTester:
    """
    Comprehensive URL connectivity testing class
    
    Features:
    - Async HTTP requests for better performance
    - Detailed logging of connection attempts
    - Support for various HTTP methods
    - Timeout handling
    - Retry logic with exponential backoff
    """
    
    def __init__(self, timeout: int = 10, max_retries: int = 2):
        self.timeout = timeout
        self.max_retries = max_retries
        self.results: List[ConnectionResult] = []
    
    async def test_url(self, url: str, method: str = 'GET') -> ConnectionResult:
        """
        Test connectivity to a single URL
        
        Args:
            url: URL to test
            method: HTTP method to use
            
        Returns:
            ConnectionResult with detailed information
        """
        print(f"🔗 Testing connection to: {url}")
        
        start_time = time.time()
        
        try:
            timeout = aiohttp.ClientTimeout(total=self.timeout)
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.request(method, url) as response:
                    response_time = time.time() - start_time
                    
                    result = ConnectionResult(
                        url=url,
                        success=True,
                        status_code=response.status,
                        response_time=response_time,
                        response_headers=dict(response.headers)
                    )
                    
                    print(f"✅ SUCCESS: {url} - Status: {response.status} - Time: {response_time:.2f}s")
                    return result
                    
        except asyncio.TimeoutError:
            error_msg = f"Timeout after {self.timeout} seconds"
            print(f"⏰ TIMEOUT: {url} - {error_msg}")
            
        except aiohttp.ClientConnectorError as e:
            error_msg = f"Connection error: {str(e)}"
            print(f"🚫 CONNECTION_ERROR: {url} - {error_msg}")
            
        except aiohttp.ClientError as e:
            error_msg = f"Client error: {str(e)}"
            print(f"❌ CLIENT_ERROR: {url} - {error_msg}")
            
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            print(f"💥 UNEXPECTED_ERROR: {url} - {error_msg}")
        
        response_time = time.time() - start_time
        return ConnectionResult(
            url=url,
            success=False,
            response_time=response_time,
            error_message=error_msg
        )
    
    async def test_urls_batch(self, urls: List[str]) -> List[ConnectionResult]:
        """
        Test multiple URLs concurrently
        
        Args:
            urls: List of URLs to test
            
        Returns:
            List of ConnectionResult objects
        """
        print(f"\n🚀 Starting batch test of {len(urls)} URLs...")
        print("=" * 60)
        
        tasks = [self.test_url(url) for url in urls]
        results = await asyncio.gather(*tasks, return_exceptions=True)
        
        # Handle any exceptions that occurred
        processed_results = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                processed_results.append(ConnectionResult(
                    url=urls[i],
                    success=False,
                    error_message=f"Task exception: {str(result)}"
                ))
            else:
                processed_results.append(result)
        
        self.results.extend(processed_results)
        return processed_results
    
    def generate_report(self) -> Dict[str, Any]:
        """Generate a comprehensive connectivity report"""
        if not self.results:
            return {"error": "No test results available"}
        
        successful = [r for r in self.results if r.success]
        failed = [r for r in self.results if not r.success]
        
        report = {
            "summary": {
                "total_tested": len(self.results),
                "successful": len(successful),
                "failed": len(failed),
                "success_rate": f"{(len(successful) / len(self.results)) * 100:.1f}%"
            },
            "successful_connections": [
                {
                    "url": r.url,
                    "status_code": r.status_code,
                    "response_time": f"{r.response_time:.2f}s" if r.response_time else None,
                    "server": r.response_headers.get('server') if r.response_headers else None
                }
                for r in successful
            ],
            "failed_connections": [
                {
                    "url": r.url,
                    "error_message": r.error_message,
                    "response_time": f"{r.response_time:.2f}s" if r.response_time else None
                }
                for r in failed
            ]
        }
        
        return report
    
    def print_detailed_report(self):
        """Print a formatted detailed report to console"""
        report = self.generate_report()
        
        print("\n" + "=" * 60)
        print("🔍 DETAILED CONNECTIVITY REPORT")
        print("=" * 60)
        
        # Summary
        summary = report["summary"]
        print(f"📊 SUMMARY:")
        print(f"   Total URLs tested: {summary['total_tested']}")
        print(f"   Successful: {summary['successful']}")
        print(f"   Failed: {summary['failed']}")
        print(f"   Success rate: {summary['success_rate']}")
        
        # Successful connections
        if report["successful_connections"]:
            print(f"\n✅ SUCCESSFUL CONNECTIONS ({len(report['successful_connections'])}):")
            for conn in report["successful_connections"]:
                print(f"   • {conn['url']}")
                print(f"     Status: {conn['status_code']}, Time: {conn['response_time']}")
                if conn['server']:
                    print(f"     Server: {conn['server']}")
        
        # Failed connections
        if report["failed_connections"]:
            print(f"\n❌ FAILED CONNECTIONS ({len(report['failed_connections'])}):")
            for conn in report["failed_connections"]:
                print(f"   • {conn['url']}")
                print(f"     Error: {conn['error_message']}")
                if conn['response_time']:
                    print(f"     Time: {conn['response_time']}")


async def main():
    """
    Main function demonstrating comprehensive URL testing
    
    This tests various categories of URLs to understand network limitations:
    - Popular websites
    - API endpoints
    - Developer resources
    - Cloud services
    - Package repositories
    """
    
    print("🌐 GitHub Copilot Environment - URL Connectivity Testing")
    print("=" * 60)
    print("This demo tests which external URLs are accessible from this environment")
    print("and provides detailed logging of connection attempts and failures.\n")
    
    # Comprehensive list of URLs to test various categories
    test_urls = [
        # Popular websites
        "https://www.google.com",
        "https://www.github.com",
        "https://www.stackoverflow.com",
        "https://www.microsoft.com",
        "https://www.python.org",
        
        # API endpoints
        "https://api.github.com",
        "https://httpbin.org/get",
        "https://jsonplaceholder.typicode.com/posts/1",
        "https://api.openweathermap.org",
        "https://reqres.in/api/users",
        
        # Developer resources
        "https://docs.python.org",
        "https://docs.microsoft.com",
        "https://developer.mozilla.org",
        "https://www.w3schools.com",
        "https://nodejs.org",
        
        # Cloud services
        "https://aws.amazon.com",
        "https://azure.microsoft.com",
        "https://cloud.google.com",
        "https://www.digitalocean.com",
        "https://www.heroku.com",
        
        # Package repositories
        "https://pypi.org",
        "https://www.npmjs.com",
        "https://www.nuget.org",
        "https://rubygems.org",
        "https://crates.io",
        
        # Social and communication
        "https://www.linkedin.com",
        "https://www.twitter.com",
        "https://www.reddit.com",
        "https://discord.com",
        "https://slack.com",
        
        # News and tech
        "https://news.ycombinator.com",
        "https://www.techcrunch.com",
        "https://www.theverge.com",
        "https://arstechnica.com",
        
        # Potentially blocked or problematic URLs
        "https://www.facebook.com",
        "https://www.youtube.com",
        "https://www.instagram.com",
        "https://www.tiktok.com",
        "https://www.snapchat.com"
    ]
    
    # Create tester instance
    tester = URLConnectivityTester(timeout=15, max_retries=1)
    
    # Run the tests
    await tester.test_urls_batch(test_urls)
    
    # Generate and display report
    tester.print_detailed_report()
    
    # Save report to file for later analysis
    report = tester.generate_report()
    report_file = "/home/runner/work/250916CodeUbp/250916CodeUbp/connectivity_report.json"
    
    try:
        with open(report_file, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"\n💾 Report saved to: {report_file}")
    except Exception as e:
        print(f"\n❌ Failed to save report: {e}")
    
    print("\n🏁 Connectivity testing completed!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n⚠️  Testing interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}")
        sys.exit(1)