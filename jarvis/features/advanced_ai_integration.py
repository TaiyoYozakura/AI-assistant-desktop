# Advanced AI Integration Module for JARVIS A.I.
# This module integrates large language models for more natural conversations,
# context awareness, and sentiment analysis

import os
import json
import requests
import time
from datetime import datetime
from dotenv import load_dotenv

class AdvancedAI:
    def __init__(self, config_path=None):
        """Initialize the advanced AI integration system"""
        # Load environment variables from .env.local file
        load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), '.env.local'))
        
        # Default configuration
        self.config = {
            "model": "gpt-3.5-turbo",  # Default model to use
            "api_key": os.getenv("LLM_API_KEY", ""),  # API key from .env.local file
            "api_endpoint": "https://api.openai.com/v1/chat/completions",
            "max_tokens": 150,  # Maximum tokens in response
            "temperature": 0.7,  # Creativity level (0.0-1.0)
            "conversation_memory": 5,  # Number of exchanges to remember
            "sentiment_analysis": True,  # Enable sentiment analysis
            "context_awareness": True,  # Enable context awareness
            "offline_fallback": True  # Fall back to rule-based responses when offline
        }
        
        # Load custom configuration if provided
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    custom_config = json.load(f)
                    self.config.update(custom_config.get("advanced_ai", {}))
            except Exception as e:
                print(f"Error loading advanced AI config: {e}")
        
        # Initialize conversation history
        self.conversation_history = []
        
        # Initialize sentiment tracking
        self.sentiment_history = []
        
        # System prompt that defines JARVIS's personality and capabilities
        self.system_prompt = (
            "You are JARVIS, an advanced AI assistant with a helpful, friendly, and slightly witty personality. "
            "You assist with various tasks including answering questions, providing information, and controlling "
            "computer functions through voice commands. Keep responses concise but informative. "
            "If asked to perform a system action you cannot directly perform, explain that you'll need to use "
            "the appropriate JARVIS module for that function."
        )
    
    def generate_response(self, user_input, context=None):
        """Generate a response using the LLM"""
        # Add user input to conversation history
        self.conversation_history.append({"role": "user", "content": user_input, "timestamp": datetime.now().isoformat()})
        
        # Trim conversation history to configured length
        if len(self.conversation_history) > self.config["conversation_memory"] * 2:  # *2 because each exchange has user and assistant messages
            self.conversation_history = self.conversation_history[-(self.config["conversation_memory"] * 2):]
        
        # Check if we have an API key
        if not self.config["api_key"] and not self.config["offline_fallback"]:
            return "I'm sorry, but my advanced AI capabilities are not configured. Please set up an API key in my configuration."
        
        # Prepare messages for API
        messages = [{"role": "system", "content": self.system_prompt}]
        
        # Add context if provided and enabled
        if context and self.config["context_awareness"]:
            context_message = "Context: " + json.dumps(context)
            messages.append({"role": "system", "content": context_message})
        
        # Add conversation history
        for entry in self.conversation_history:
            if entry["role"] in ["user", "assistant"]:
                messages.append({"role": entry["role"], "content": entry["content"]})
        
        # Try to get response from API
        try:
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.config['api_key']}"
            }
            
            payload = {
                "model": self.config["model"],
                "messages": messages,
                "max_tokens": self.config["max_tokens"],
                "temperature": self.config["temperature"]
            }
            
            response = requests.post(
                self.config["api_endpoint"],
                headers=headers,
                json=payload,
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                ai_response = result["choices"][0]["message"]["content"]
                
                # Add response to conversation history
                self.conversation_history.append({"role": "assistant", "content": ai_response, "timestamp": datetime.now().isoformat()})
                
                # Perform sentiment analysis if enabled
                if self.config["sentiment_analysis"]:
                    self._analyze_sentiment(user_input)
                
                return ai_response
            else:
                print(f"API error: {response.status_code} - {response.text}")
                if self.config["offline_fallback"]:
                    return self._offline_response(user_input)
                return f"I encountered an error communicating with my AI service. Status code: {response.status_code}"
                
        except Exception as e:
            print(f"Error in AI response generation: {e}")
            if self.config["offline_fallback"]:
                return self._offline_response(user_input)
            return "I'm having trouble connecting to my advanced AI capabilities right now. Please check your internet connection."
    
    def _offline_response(self, user_input):
        """Generate a rule-based response when offline"""
        user_input = user_input.lower()
        
        # Simple rule-based responses
        if "hello" in user_input or "hi" in user_input:
            return "Hello! I'm operating in offline mode with limited capabilities."
        
        elif "how are you" in user_input:
            return "I'm functioning within normal parameters, though I'm currently in offline mode."
        
        elif "thank" in user_input:
            return "You're welcome! Happy to assist even in offline mode."
        
        elif "weather" in user_input:
            return "I can't check the weather while offline. Please check my connection to enable full functionality."
        
        elif "time" in user_input:
            current_time = datetime.now().strftime("%H:%M")
            return f"The current time is {current_time}. Note that I'm currently in offline mode."
        
        elif "joke" in user_input:
            jokes = [
                "Why don't scientists trust atoms? Because they make up everything!",
                "Why did the scarecrow win an award? Because he was outstanding in his field!",
                "I'm reading a book about anti-gravity. It's impossible to put down!"
            ]
            return jokes[int(time.time()) % len(jokes)]
        
        else:
            return "I'm currently in offline mode with limited capabilities. I'll have more functionality when my connection is restored."
    
    def _analyze_sentiment(self, text):
        """Analyze sentiment of user input"""
        # Simple rule-based sentiment analysis
        positive_words = ["happy", "good", "great", "excellent", "wonderful", "love", "like", "thanks", "thank you"]
        negative_words = ["sad", "bad", "terrible", "awful", "hate", "dislike", "angry", "upset", "frustrated"]
        
        text_lower = text.lower()
        positive_count = sum(1 for word in positive_words if word in text_lower)
        negative_count = sum(1 for word in negative_words if word in text_lower)
        
        # Determine sentiment
        if positive_count > negative_count:
            sentiment = "positive"
        elif negative_count > positive_count:
            sentiment = "negative"
        else:
            sentiment = "neutral"
        
        # Store sentiment
        self.sentiment_history.append({
            "text": text,
            "sentiment": sentiment,
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep history limited
        if len(self.sentiment_history) > 20:
            self.sentiment_history = self.sentiment_history[-20:]
        
        return sentiment
    
    def get_user_sentiment(self):
        """Get the overall user sentiment based on recent interactions"""
        if not self.sentiment_history:
            return "neutral"
        
        # Count sentiments in recent history
        sentiment_counts = {"positive": 0, "negative": 0, "neutral": 0}
        for entry in self.sentiment_history[-5:]:  # Look at last 5 entries
            sentiment_counts[entry["sentiment"]] += 1
        
        # Determine dominant sentiment
        if sentiment_counts["positive"] > sentiment_counts["negative"] and sentiment_counts["positive"] > sentiment_counts["neutral"]:
            return "positive"
        elif sentiment_counts["negative"] > sentiment_counts["positive"] and sentiment_counts["negative"] > sentiment_counts["neutral"]:
            return "negative"
        else:
            return "neutral"
    
    def save_config(self, config_path):
        """Save current configuration to file"""
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(config_path), exist_ok=True)
            
            # Load existing config if it exists
            full_config = {}
            if os.path.exists(config_path):
                with open(config_path, 'r') as f:
                    full_config = json.load(f)
            
            # Update advanced AI section
            full_config["advanced_ai"] = self.config
            
            # Save updated config
            with open(config_path, 'w') as f:
                json.dump(full_config, f, indent=4)
                
            print(f"Advanced AI configuration saved to {config_path}")
            return True
        except Exception as e:
            print(f"Error saving advanced AI config: {e}")
            return False
    
    def clear_conversation_history(self):
        """Clear the conversation history"""
        self.conversation_history = []
        return True

# Example usage
if __name__ == "__main__":
    # Create instance with default settings
    ai = AdvancedAI()
    
    # Example interaction
    response = ai.generate_response("Hello, how are you today?")
    print(f"JARVIS: {response}")