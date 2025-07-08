# Email Integration Module for JARVIS A.I.
# This module enables reading and sending emails through voice commands

import os
import json
import smtplib
import imaplib
import email
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import decode_header
from datetime import datetime, timedelta
import re
import time

class EmailIntegration:
    def __init__(self, config_path=None):
        """Initialize the email integration system"""
        # Default configuration
        self.config = {
            "smtp_server": "smtp.gmail.com",
            "smtp_port": 587,
            "imap_server": "imap.gmail.com",
            "imap_port": 993,
            "email_address": "",
            "password": "",  # App password for Gmail
            "signature": "\n\nSent via JARVIS A.I. Assistant",
            "max_emails_to_read": 5,
            "contacts": {}  # Dictionary of contact names to email addresses
        }
        
        # Load custom configuration if provided
        if config_path and os.path.exists(config_path):
            try:
                with open(config_path, 'r') as f:
                    custom_config = json.load(f)
                    self.config.update(custom_config.get("email", {}))
            except Exception as e:
                print(f"Error loading email config: {e}")
        
        # Initialize connection variables
        self.smtp_connection = None
        self.imap_connection = None
    
    def connect_smtp(self):
        """Connect to SMTP server for sending emails"""
        if not self.config["email_address"] or not self.config["password"]:
            print("Email credentials not configured")
            return False
        
        try:
            # Create SMTP connection
            self.smtp_connection = smtplib.SMTP(self.config["smtp_server"], self.config["smtp_port"])
            self.smtp_connection.ehlo()
            self.smtp_connection.starttls()
            self.smtp_connection.login(self.config["email_address"], self.config["password"])
            return True
        except Exception as e:
            print(f"SMTP connection error: {e}")
            self.smtp_connection = None
            return False
    
    def connect_imap(self):
        """Connect to IMAP server for reading emails"""
        if not self.config["email_address"] or not self.config["password"]:
            print("Email credentials not configured")
            return False
        
        try:
            # Create IMAP connection
            self.imap_connection = imaplib.IMAP4_SSL(self.config["imap_server"], self.config["imap_port"])
            self.imap_connection.login(self.config["email_address"], self.config["password"])
            return True
        except Exception as e:
            print(f"IMAP connection error: {e}")
            self.imap_connection = None
            return False
    
    def disconnect(self):
        """Disconnect from email servers"""
        if self.smtp_connection:
            try:
                self.smtp_connection.quit()
            except:
                pass
            self.smtp_connection = None
        
        if self.imap_connection:
            try:
                self.imap_connection.logout()
            except:
                pass
            self.imap_connection = None
    
    def send_email(self, recipient, subject, body, cc=None, bcc=None):
        """Send an email"""
        # Check if recipient is a known contact
        if recipient in self.config["contacts"]:
            recipient_email = self.config["contacts"][recipient]
        else:
            recipient_email = recipient  # Assume it's an email address
        
        # Validate email format
        if not self._validate_email(recipient_email):
            return False, f"Invalid email address: {recipient_email}"
        
        # Connect to SMTP if not already connected
        if not self.smtp_connection and not self.connect_smtp():
            return False, "Failed to connect to email server"
        
        try:
            # Create message
            msg = MIMEMultipart()
            msg["From"] = self.config["email_address"]
            msg["To"] = recipient_email
            msg["Subject"] = subject
            
            # Add CC if provided
            if cc:
                if isinstance(cc, list):
                    cc_emails = [self.config["contacts"].get(c, c) for c in cc]
                    msg["Cc"] = ", ".join(cc_emails)
                else:
                    cc_email = self.config["contacts"].get(cc, cc)
                    msg["Cc"] = cc_email
            
            # Add BCC if provided (not visible in message headers)
            bcc_emails = []
            if bcc:
                if isinstance(bcc, list):
                    bcc_emails = [self.config["contacts"].get(b, b) for b in bcc]
                else:
                    bcc_emails = [self.config["contacts"].get(bcc, bcc)]
            
            # Add signature to body
            full_body = body + self.config["signature"]
            msg.attach(MIMEText(full_body, "plain"))
            
            # Prepare recipients list (to + cc + bcc)
            recipients = [recipient_email]
            if cc:
                if isinstance(cc, list):
                    recipients.extend(cc_emails)
                else:
                    recipients.append(cc_email)
            if bcc_emails:
                recipients.extend(bcc_emails)
            
            # Send email
            self.smtp_connection.sendmail(self.config["email_address"], recipients, msg.as_string())
            return True, f"Email sent to {recipient_email}"
            
        except Exception as e:
            print(f"Error sending email: {e}")
            return False, f"Failed to send email: {str(e)}"
    
    def read_emails(self, folder="inbox", limit=None, unread_only=False, from_contact=None, days=1):
        """Read emails from specified folder"""
        if limit is None:
            limit = self.config["max_emails_to_read"]
        
        # Connect to IMAP if not already connected
        if not self.imap_connection and not self.connect_imap():
            return False, "Failed to connect to email server", []
        
        try:
            # Select folder
            self.imap_connection.select(folder)
            
            # Build search criteria
            search_criteria = []
            
            # Filter by date (default: last day)
            date_since = (datetime.now() - timedelta(days=days)).strftime("%d-%b-%Y")
            search_criteria.append(f'SINCE "{date_since}"')
            
            # Filter by unread status if requested
            if unread_only:
                search_criteria.append("UNSEEN")
            
            # Filter by sender if specified
            if from_contact:
                if from_contact in self.config["contacts"]:
                    from_email = self.config["contacts"][from_contact]
                else:
                    from_email = from_contact  # Assume it's an email address
                
                search_criteria.append(f'FROM "{from_email}"')
            
            # Execute search
            search_query = " ".join(search_criteria) if search_criteria else "ALL"
            status, message_ids = self.imap_connection.search(None, search_query)
            
            if status != "OK":
                return False, f"Search failed: {status}", []
            
            # Get list of email IDs
            email_ids = message_ids[0].split()
            
            # Limit number of emails to process
            if limit > 0 and len(email_ids) > limit:
                email_ids = email_ids[-limit:]  # Get most recent emails
            
            # Process emails
            emails = []
            for email_id in reversed(email_ids):  # Process newest first
                status, msg_data = self.imap_connection.fetch(email_id, "(RFC822)")
                
                if status != "OK":
                    continue
                
                # Parse email message
                raw_email = msg_data[0][1]
                email_message = email.message_from_bytes(raw_email)
                
                # Extract subject
                subject = ""
                if "Subject" in email_message:
                    subject_header = decode_header(email_message["Subject"])[0]
                    if isinstance(subject_header[0], bytes):
                        subject = subject_header[0].decode(subject_header[1] or "utf-8")
                    else:
                        subject = subject_header[0]
                
                # Extract sender
                sender = ""
                if "From" in email_message:
                    from_header = decode_header(email_message["From"])[0]
                    if isinstance(from_header[0], bytes):
                        sender = from_header[0].decode(from_header[1] or "utf-8")
                    else:
                        sender = from_header[0]
                
                # Extract date
                date = ""
                if "Date" in email_message:
                    date = email_message["Date"]
                
                # Extract body
                body = ""
                if email_message.is_multipart():
                    for part in email_message.walk():
                        content_type = part.get_content_type()
                        content_disposition = str(part.get("Content-Disposition"))
                        
                        # Skip attachments
                        if "attachment" in content_disposition:
                            continue
                        
                        # Get text content
                        if content_type == "text/plain":
                            payload = part.get_payload(decode=True)
                            if payload:
                                charset = part.get_content_charset() or "utf-8"
                                body = payload.decode(charset, errors="replace")
                                break
                else:
                    payload = email_message.get_payload(decode=True)
                    if payload:
                        charset = email_message.get_content_charset() or "utf-8"
                        body = payload.decode(charset, errors="replace")
                
                # Truncate body if too long
                if len(body) > 500:
                    body = body[:500] + "..."
                
                # Add email to results
                emails.append({
                    "id": email_id.decode(),
                    "subject": subject,
                    "sender": sender,
                    "date": date,
                    "body": body
                })
            
            return True, f"Retrieved {len(emails)} emails", emails
            
        except Exception as e:
            print(f"Error reading emails: {e}")
            return False, f"Failed to read emails: {str(e)}", []
    
    def mark_as_read(self, email_id):
        """Mark an email as read"""
        if not self.imap_connection and not self.connect_imap():
            return False, "Failed to connect to email server"
        
        try:
            self.imap_connection.store(email_id.encode(), "+FLAGS", "\\Seen")
            return True, "Email marked as read"
        except Exception as e:
            print(f"Error marking email as read: {e}")
            return False, f"Failed to mark email as read: {str(e)}"
    
    def add_contact(self, name, email_address):
        """Add a contact to the contacts list"""
        if not self._validate_email(email_address):
            return False, f"Invalid email address: {email_address}"
        
        self.config["contacts"][name.lower()] = email_address
        return True, f"Contact {name} added with email {email_address}"
    
    def get_contact(self, name):
        """Get a contact's email address"""
        name_lower = name.lower()
        if name_lower in self.config["contacts"]:
            return True, self.config["contacts"][name_lower]
        else:
            return False, f"Contact {name} not found"
    
    def _validate_email(self, email_address):
        """Validate email address format"""
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(email_regex, email_address) is not None
    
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
            
            # Update email section
            full_config["email"] = self.config
            
            # Save updated config
            with open(config_path, 'w') as f:
                json.dump(full_config, f, indent=4)
                
            print(f"Email configuration saved to {config_path}")
            return True
        except Exception as e:
            print(f"Error saving email config: {e}")
            return False

# Example usage
if __name__ == "__main__":
    # Create instance with default settings
    email_manager = EmailIntegration()
    
    # Example: Add a contact
    email_manager.add_contact("Test", "test@example.com")
    
    # Example: Send an email
    success, message = email_manager.send_email("Test", "Test Email", "This is a test email from JARVIS.")
    print(message)
    
    # Example: Read emails
    success, message, emails = email_manager.read_emails(unread_only=True, limit=3)
    print(message)
    for email in emails:
        print(f"From: {email['sender']}\nSubject: {email['subject']}\n")
    
    # Clean up
    email_manager.disconnect()