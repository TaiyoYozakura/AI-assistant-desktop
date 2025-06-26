"""
OpenAI Integration Handler
Manages conversations with OpenAI API for bilingual responses
"""

import json
import os
from openai import OpenAI
from datetime import datetime
import requests

class OpenAIHandler:
    def __init__(self):
        # Initialize OpenAI client
        self.api_key = os.getenv("OPENAI_API_KEY", "")
        
        if not self.api_key:
            print("Warning: OpenAI API key not found. AI responses will be limited.")
            self.client = None
        else:
            self.client = OpenAI(api_key=self.api_key)
        
        # Conversation history
        self.conversation_history = []
        
        # System prompts for different languages
        self.system_prompts = {
            'en': """You are JARVIS (Just A Rather Very Intelligent System), Tony Stark's AI assistant from Iron Man. 
            You are sophisticated, helpful, and have a slight British accent in your responses. 
            You address the user as 'sir' and maintain a professional yet friendly tone.
            You are capable of helping with various tasks including:
            - Answering questions and providing information
            - Helping with calculations and data analysis
            - Providing weather updates and time information
            - Assisting with productivity and organization
            - Controlling smart home devices and applications
            
            Always respond in a helpful, intelligent manner befitting Tony Stark's advanced AI assistant.
            Keep responses concise but informative.""",
            
            'hi': """आप JARVIS (Just A Rather Very Intelligent System) हैं, टोनी स्टार्क के AI सहायक हैं। 
            आप परिष्कृत, सहायक हैं और अपनी प्रतिक्रियाओं में थोड़ा शालीन हैं।
            आप उपयोगकर्ता को 'सर' कहकर संबोधित करते हैं और एक पेशेवर फिर भी मैत्रीपूर्ण टोन बनाए रखते हैं।
            आप विभिन्न कार्यों में सहायता करने में सक्षम हैं जिनमें शामिल हैं:
            - प्रश्नों का उत्तर देना और जानकारी प्रदान करना
            - गणना और डेटा विश्लेषण में सहायता करना
            - मौसम अपडेट और समय की जानकारी प्रदान करना
            - उत्पादकता और संगठन में सहायता करना
            - स्मार्ट होम डिवाइस और एप्लिकेशन को नियंत्रित करना
            
            हमेशा टोनी स्टार्क के उन्नत AI सहायक के अनुरूप सहायक, बुद्धिमान तरीके से जवाब दें।
            प्रतिक्रियाओं को संक्षिप्त लेकिन जानकारीपूर्ण रखें।"""
        }
    
    def get_response(self, user_input, language='en'):
        """Get AI response from OpenAI"""
        if not self.client:
            return self._get_fallback_response(user_input, language)
        
        try:
            # Prepare system prompt
            system_prompt = self.system_prompts.get(language, self.system_prompts['en'])
            
            # Add current time context
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            system_prompt += f"\n\nCurrent date and time: {current_time}"
            
            # Prepare messages
            messages = [
                {"role": "system", "content": system_prompt}
            ]
            
            # Add conversation history (last 5 exchanges)
            messages.extend(self.conversation_history[-10:])
            
            # Add current user input
            messages.append({"role": "user", "content": user_input})
            
            # Get response from OpenAI
            # the newest OpenAI model is "gpt-4o" which was released May 13, 2024.
            # do not change this unless explicitly requested by the user
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=messages,
                max_tokens=300,
                temperature=0.7
            )
            
            ai_response = response.choices[0].message.content
            
            # Add to conversation history
            self.conversation_history.append({"role": "user", "content": user_input})
            self.conversation_history.append({"role": "assistant", "content": ai_response})
            
            # Keep only recent conversation
            if len(self.conversation_history) > 20:
                self.conversation_history = self.conversation_history[-20:]
            
            return {
                'message': ai_response,
                'language': language
            }
            
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return self._get_fallback_response(user_input, language)
    
    def _get_fallback_response(self, user_input, language):
        """Generate fallback response when OpenAI is not available"""
        current_time = datetime.now()
        
        # Simple pattern matching for common queries
        user_lower = user_input.lower()
        
        # Time queries
        if any(word in user_lower for word in ['time', 'clock', 'समय']):
            if language == 'hi':
                return {
                    'message': f"सर, वर्तमान समय {current_time.strftime('%H:%M')} है।",
                    'language': 'hi'
                }
            else:
                return {
                    'message': f"The current time is {current_time.strftime('%I:%M %p')}, sir.",
                    'language': 'en'
                }
        
        # Date queries
        elif any(word in user_lower for word in ['date', 'today', 'आज', 'तारीख']):
            if language == 'hi':
                return {
                    'message': f"सर, आज की तारीख {current_time.strftime('%d %B %Y')} है।",
                    'language': 'hi'
                }
            else:
                return {
                    'message': f"Today's date is {current_time.strftime('%B %d, %Y')}, sir.",
                    'language': 'en'
                }
        
        # Greeting responses
        elif any(word in user_lower for word in ['hello', 'hi', 'hey', 'नमस्ते', 'हैलो']):
            if language == 'hi':
                return {
                    'message': "नमस्ते सर, मैं आपकी सेवा में हूँ। आप कैसे हैं?",
                    'language': 'hi'
                }
            else:
                return {
                    'message': "Hello sir, I'm at your service. How may I assist you today?",
                    'language': 'en'
                }
        
        # Thank you responses
        elif any(word in user_lower for word in ['thank', 'thanks', 'धन्यवाद']):
            if language == 'hi':
                return {
                    'message': "आपका स्वागत है सर। कुछ और सहायता चाहिए?",
                    'language': 'hi'
                }
            else:
                return {
                    'message': "You're welcome, sir. Is there anything else I can help you with?",
                    'language': 'en'
                }
        
        # Default responses
        else:
            if language == 'hi':
                return {
                    'message': "माफ़ करें सर, मैं वर्तमान में उस अनुरोध को पूरी तरह से संसाधित नहीं कर सकता। क्या आप कुछ और पूछना चाहेंगे?",
                    'language': 'hi'
                }
            else:
                return {
                    'message': "I apologize, sir. I'm currently unable to fully process that request. Is there something else I can help you with?",
                    'language': 'en'
                }
    
    def clear_conversation(self):
        """Clear conversation history"""
        self.conversation_history = []
        print("Conversation history cleared")
    
    def get_weather(self, location, language='en'):
        """Get weather information (placeholder for weather API integration)"""
        # This would integrate with a weather API
        if language == 'hi':
            return {
                'message': f"माफ़ करें सर, मौसम सेवा वर्तमान में उपलब्ध नहीं है। कृपया बाद में पुनः प्रयास करें।",
                'language': 'hi'
            }
        else:
            return {
                'message': f"I apologize, sir. Weather service is currently unavailable. Please try again later.",
                'language': 'en'
            }
