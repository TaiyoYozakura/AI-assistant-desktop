#!/usr/bin/env python3
"""
Test script for GitHub repository confirmation system
"""

def test_confirmation_logic():
    """Test the confirmation logic with different inputs"""
    
    def test_confirmation(input_text):
        """Simulate the confirmation logic"""
        input_lower = input_text.lower()
        
        # Test repository creation confirmation
        if "confirm" in input_lower or "create" in input_lower or "sure" in input_lower:
            print(f"✅ '{input_text}' -> CONFIRMED")
            return True
        elif "reject" in input_lower or "no" in input_lower or "cancel" in input_lower:
            print(f"❌ '{input_text}' -> REJECTED")
            return False
        else:
            print(f"❓ '{input_text}' -> UNKNOWN (defaulting to reject)")
            return False
    
    def test_privacy_choice(input_text):
        """Simulate the privacy choice logic"""
        input_lower = input_text.lower()
        
        if "confirm" in input_lower or "private" in input_lower:
            print(f"🔒 '{input_text}' -> PRIVATE")
            return True
        elif "reject" in input_lower or "public" in input_lower:
            print(f"🌐 '{input_text}' -> PUBLIC")
            return False
        else:
            print(f"❓ '{input_text}' -> UNKNOWN (defaulting to public)")
            return False
    
    print("🧪 Testing GitHub Repository Confirmation System")
    print("=" * 50)
    
    # Test repository creation confirmations
    print("\n📝 Repository Creation Confirmations:")
    test_confirmation("confirm")
    test_confirmation("reject")
    test_confirmation("yes")
    test_confirmation("no")
    test_confirmation("create")
    test_confirmation("cancel")
    test_confirmation("maybe")
    
    # Test privacy choices
    print("\n🔒 Privacy Choices:")
    test_privacy_choice("confirm")
    test_privacy_choice("reject")
    test_privacy_choice("private")
    test_privacy_choice("public")
    test_privacy_choice("yes")
    test_privacy_choice("no")
    test_privacy_choice("maybe")
    
    print("\n✅ Confirmation system test completed!")

if __name__ == "__main__":
    test_confirmation_logic() 