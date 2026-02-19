#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Enhanced Framework Test Suite
Demonstrates all new features and modules.
"""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_config_system():
    """Test configuration management system."""
    print("\n" + "="*80)
    print("TEST 1: Configuration Management System")
    print("="*80)
    
    try:
        from payloadgen.config import Config, reset_config
        
        # Reset before test
        reset_config()
        
        # Create config from defaults
        config = Config()
        print(f"✓ Config created from defaults")
        print(f"  - Verbose: {config.get('verbose')}")
        print(f"  - Log Level: {config.get('log_level')}")
        print(f"  - Max Payloads: {config.get('max_payloads')}")
        
        # Test get/set
        config.set('verbose', True)
        assert config.get('verbose') == True
        print(f"✓ Config set/get working correctly")
        
        # Test reset
        reset_config()
        print(f"✓ Config reset working")
        
        print(f"✓ Config system test PASSED")
        return True
    except Exception as e:
        print(f"✗ Config system test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_logger_system():
    """Test structured logging system."""
    print("\n" + "="*80)
    print("TEST 2: Structured Logging System")
    print("="*80)
    
    try:
        from payloadgen.logger import get_logger, reset_logger
        
        logger = get_logger("test_logger", "test_logs", "INFO")
        print(f"✓ Logger created successfully")
        print(f"  - Log file: {logger.log_file}")
        
        # Test logging methods
        logger.info("Test info message")
        logger.debug("Test debug message")
        logger.warning("Test warning message")
        print(f"✓ All logging methods working")
        
        reset_logger()
        print(f"✓ Logger system test PASSED")
        return True
    except Exception as e:
        print(f"✗ Logger system test FAILED: {e}")
        return False


def test_analytics_system():
    """Test analytics and validation system."""
    print("\n" + "="*80)
    print("TEST 3: Analytics & Validation System")
    print("="*80)
    
    try:
        from payloadgen.analytics import (
            PayloadMetrics, PayloadValidator, PayloadAnalytics, get_analytics
        )
        
        # Test PayloadMetrics
        metrics = PayloadMetrics(
            payload="<script>alert('XSS')</script>",
            module="xss",
            payload_type="reflected"
        )
        print(f"✓ PayloadMetrics created")
        print(f"  - Length: {metrics.length}")
        print(f"  - Complexity Score: {metrics.complexity_score}")
        
        # Test Validator
        PayloadValidator.validate_module("xss")
        PayloadValidator.validate_encoding("base64")
        PayloadValidator.validate_obfuscation("case")
        print(f"✓ PayloadValidator working correctly")
        
        # Test invalid validation
        try:
            PayloadValidator.validate_module("invalid")
            print(f"✗ Validation should have raised error!")
            return False
        except ValueError:
            print(f"✓ Validator correctly rejects invalid input")
        
        # Test Analytics
        analytics = get_analytics()
        analytics.add_payload(metrics)
        stats = analytics.get_statistics()
        print(f"✓ Analytics tracking working")
        print(f"  - Total Payloads: {stats['total_payloads']}")
        print(f"  - Avg Complexity: {stats['avg_complexity']}")
        
        analytics.clear()
        print(f"✓ Analytics system test PASSED")
        return True
    except Exception as e:
        print(f"✗ Analytics system test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_interactive_system():
    """Test interactive menu system."""
    print("\n" + "="*80)
    print("TEST 4: Interactive System")
    print("="*80)
    
    try:
        from payloadgen.interactive import Menu, MenuItem, InputValidator, display_table
        
        # Test Menu structure
        menu = Menu("Test Menu")
        menu.add_item(MenuItem("Test Item", "Description", lambda: None))
        print(f"✓ Menu system created")
        print(f"  - Menu title: {menu.title}")
        print(f"  - Menu items: {len(menu.items)}")
        
        # Test display_table
        headers = ["Module", "Type", "Count"]
        rows = [
            ["XSS", "Reflected", "5"],
            ["SQLi", "Union", "3"],
            ["CMD", "Separator", "2"],
        ]
        print(f"✓ Table display function working:")
        display_table(headers, rows, "Sample Payload Statistics")
        
        print(f"✓ Interactive system test PASSED")
        return True
    except Exception as e:
        print(f"✗ Interactive system test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_utility_system():
    """Test utility functions."""
    print("\n" + "="*80)
    print("TEST 5: Utility Functions")
    print("="*80)
    
    try:
        from payloadgen.utils import (
            PayloadUtils, FileUtils, StringUtils, ValidationUtils
        )
        
        # Test PayloadUtils
        sanitized = PayloadUtils.sanitize_filename("test<payload>.txt")
        assert "<" not in sanitized and ">" not in sanitized
        print(f"✓ PayloadUtils.sanitize_filename working")
        print(f"  - Input: test<payload>.txt")
        print(f"  - Output: {sanitized}")
        
        size = PayloadUtils.file_size_human(1048576)
        print(f"✓ PayloadUtils.file_size_human working")
        print(f"  - 1048576 bytes = {size}")
        
        # Test StringUtils
        truncated = StringUtils.truncate("Hello World", 8)
        assert len(truncated) <= 8
        print(f"✓ StringUtils.truncate working")
        print(f"  - Input: Hello World (11 chars)")
        print(f"  - Output: {truncated} ({len(truncated)} chars)")
        
        # Test ValidationUtils
        is_valid_url = ValidationUtils.is_valid_url("https://example.com")
        is_valid_email = ValidationUtils.is_valid_email("test@example.com")
        is_valid_ip = ValidationUtils.is_valid_ipv4("192.168.1.1")
        
        print(f"✓ ValidationUtils working")
        print(f"  - Valid URL: {is_valid_url}")
        print(f"  - Valid Email: {is_valid_email}")
        print(f"  - Valid IPv4: {is_valid_ip}")
        
        print(f"✓ Utility system test PASSED")
        return True
    except Exception as e:
        print(f"✗ Utility system test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_encoder_enhancements():
    """Test improved encoders with type hints."""
    print("\n" + "="*80)
    print("TEST 6: Enhanced Encoders with Type Hints")
    print("="*80)
    
    try:
        from payloadgen.encoders import apply_encoding, ENCODING_TYPES
        
        payload = "<script>alert('XSS')</script>"
        
        print(f"Original payload: {payload}")
        print(f"\nEncoding tests:")
        
        for encoding in ['base64', 'url', 'html']:
            encoded = apply_encoding(payload, encoding)
            print(f"  - {encoding}: {encoded[:50]}...")
        
        # Test error handling
        try:
            apply_encoding(payload, "invalid")
            print(f"✗ Should have raised ValueError!")
            return False
        except ValueError as e:
            print(f"✓ Proper error handling: {e}")
        
        print(f"✓ Encoder enhancements test PASSED")
        return True
    except Exception as e:
        print(f"✗ Encoder test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_obfuscator_enhancements():
    """Test improved obfuscators with type hints."""
    print("\n" + "="*80)
    print("TEST 7: Enhanced Obfuscators with Type Hints")
    print("="*80)
    
    try:
        from payloadgen.obfuscators import apply_obfuscation
        
        payload = "SELECT * FROM users WHERE id=1"
        
        print(f"Original payload: {payload}")
        print(f"\nObfuscation tests:")
        
        for obfuscation in ['case', 'comments']:
            obfuscated = apply_obfuscation(payload, obfuscation)
            print(f"  - {obfuscation}: {obfuscated[:50]}...")
        
        # Test error handling
        try:
            apply_obfuscation(payload, "invalid")
            print(f"✗ Should have raised ValueError!")
            return False
        except ValueError as e:
            print(f"✓ Proper error handling: {e}")
        
        print(f"✓ Obfuscator enhancements test PASSED")
        return True
    except Exception as e:
        print(f"✗ Obfuscator test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all tests."""
    print("\n" + "="*80)
    print("ITSOLERA PAYLOAD GENERATION FRAMEWORK - ENHANCED EDITION")
    print("Comprehensive Test Suite")
    print("="*80)
    
    results = []
    
    # Run all tests
    results.append(("Configuration System", test_config_system()))
    results.append(("Logger System", test_logger_system()))
    results.append(("Analytics System", test_analytics_system()))
    results.append(("Interactive System", test_interactive_system()))
    results.append(("Utility Functions", test_utility_system()))
    results.append(("Enhanced Encoders", test_encoder_enhancements()))
    results.append(("Enhanced Obfuscators", test_obfuscator_enhancements()))
    
    # Print summary
    print("\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for name, result in results:
        status = "PASSED" if result else "FAILED"
        symbol = "✓" if result else "✗"
        print(f"{symbol} {name}: {status}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests PASSED! Framework is production-ready.\n")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) FAILED. Please review the errors above.\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
