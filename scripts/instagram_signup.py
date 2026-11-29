#!/usr/bin/env python3
"""
Instagram Account Creation Script using Playwright - Improved version
Creates account for echo.creature.ai
"""

from playwright.sync_api import sync_playwright, TimeoutError as PlaywrightTimeout
import time

# Form data
FORM_DATA = {
    "email": "echo.creature.ai@gmail.com",
    "password": "Echo_Creates_2026_Secure!",
    "birthday": "11/23/1990",  # Born November 23, 1990
    "username": "echo.creature.ai"
}

def create_instagram_account():
    """Create Instagram account using Playwright automation"""
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)  # Run in visible mode for debugging
        page = browser.new_page()
        
        print("=" * 60)
        print("Starting Instagram Account Creation")
        print("=" * 60)
        
        try:
            print("\n1. Navigating to Instagram signup...")
            page.goto("https://www.instagram.com/accounts/emailsignup/")
            
            # Wait for the form to load with various selectors
            selectors_to_wait = [
                "input[name='email']",
                '[placeholder*="email"]',
                '.email-input',
                'input[type="email"]',
                'input[autocomplete="username"]',  # Sometimes email field has autocomplete=username
                'input[autofill]',
            ]
            
            for selector in selectors_to_wait:
                try:
                    element = page.locator(selector).first
                    if element.is_visible() or element.is_enabled():
                        print(f"   Found form element with selector: {selector}")
                        break
                except Exception as e:
                    continue
            
            # Wait for any input fields to be available
            try:
                page.wait_for_selector("input", state="visible", timeout=30000)
                print("2. Form inputs are now visible")
            except PlaywrightTimeout:
                print("   Could not find form inputs, trying alternative approach...")
            
            # Try to fill the email field - Instagram might have changed their form structure
            # Let's try multiple selectors for the email field
            email_selectors = [
                'input[name="email"]',
                '[autocomplete="username"]',  # Sometimes used for email on some sites
                'input[autofill]',
                'input[type="email"]',
                '.x1lzcvfh',  # Instagram's typical class names
            ]
            
            email_filled = False
            for selector in email_selectors:
                try:
                    element = page.locator(selector).first
                    if element.is_enabled():
                        print(f"   Filling email with selector: {selector}")
                        element.fill(FORM_DATA["email"])
                        print(f"   Email filled successfully")
                        email_filled = True
                        break
                except Exception as e:
                    print(f"   Could not fill with {selector}: {e}")
            
            if not email_filled:
                # Try to click on the first visible input and then type
                try:
                    inputs = page.locator("input").filter(has={"is_enabled": True})
                    if inputs.count() > 0:
                        print(f"   Found {inputs.count()} enabled input elements")
                        first_input = inputs.first
                        # Clear any existing content
                        first_input.clear()
                        # Type the email
                        first_input.fill(FORM_DATA["email"])
                        print(f"   Filled first available input with email")
                except Exception as e:
                    print(f"   Could not find enabled inputs: {e}")
            
            # Fill in password - this is usually below the email field
            try:
                page.fill('input[name="password"]', FORM_DATA["password"])
                print("3. Password filled successfully")
            except PlaywrightTimeout:
                print("   Could not find password field with name='password'")
                
            # Try alternative selectors for password
            try:
                page.fill('[autocomplete="current-password"]', FORM_DATA["password"])
                print("   Filled password with autocomplete=current-password")
            except Exception as e:
                print(f"   Could not fill password with alternate selector: {e}")
            
            # Handle birthday - Instagram uses date pickers that might be hidden until clicked
            try:
                # Try to find birthday input or select elements
                birthday_selectors = [
                    'input[name="birthday"]',
                    '[name*="birthday"]',
                    '.birthday-input',
                    '[data-testid*="birthday"]',  # Instagram uses data-testid
                ]
                
                for selector in birthday_selectors:
                    try:
                        element = page.locator(selector).first
                        if element.is_enabled():
                            print(f"   Found birthday input with selector: {selector}")
                            # Try to fill the birthday directly
                            element.fill(FORM_DATA["birthday"])
                            print(f"   Birthday filled with: {FORM_DATA['birthday']}")
                            break
                    except Exception as e:
                        continue
            except Exception as e:
                print(f"   Could not fill birthday: {e}")
            
            # Fill in username field
            try:
                page.fill('input[name="username"]', FORM_DATA["username"])
                print("4. Username filled successfully")
            except PlaywrightTimeout:
                print("   Could not find username field with name='username'")
                
            # Try alternative selectors for username
            try:
                page.fill('[autocomplete="username"]', FORM_DATA["username"])
                print("   Filled username with autocomplete=username")
            except Exception as e:
                print(f"   Could not fill username with alternate selector: {e}")
            
            # Wait a bit for the form to update
            time.sleep(2)
            
            # Check what fields are currently filled
            try:
                inputs = page.locator("input").filter(has={"is_enabled": True})
                if inputs.count() > 0:
                    print(f"\n5. Current state of enabled inputs:")
                    for i in range(inputs.count()):
                        input_elem = inputs.nth(i)
                        try:
                            value = input_elem.input_value()
                            label = input_elem.evaluate("el => el.getAttribute('placeholder') || el.getAttribute('aria-label') || ''")
                            print(f"   Input {i}: placeholder='{label}', value='{value[:50]}...'")
                        except Exception as e:
                            print(f"   Input {i}: could not read (error: {e})")
            except Exception as e:
                print(f"   Could not enumerate inputs: {e}")
            
            # Try to find and click submit button
            try:
                submit_selectors = [
                    'button[type="submit"]',
                    '[type="submit"]',
                    '.signup-button',
                    '[data-testid*="submit"]',
                ]
                
                for selector in submit_selectors:
                    try:
                        submit_elem = page.locator(selector).first
                        if submit_elem.is_visible():
                            print(f"   Found submit button with selector: {selector}")
                            print("   Clicking submit button...")
                            submit_elem.click()
                            print("   Submit button clicked successfully")
                            
                            # Wait for navigation or response
                            page.wait_for_timeout(5000)
                            
                            # Check the current URL to see if we were redirected
                            new_url = page.url
                            print(f"6. New URL: {new_url}")
                            
                            if "accounts/oktfb/" in new_url or "login/" in new_url or "emailconfirmed/" in new_url or "success/" in new_url:
                                print("   SUCCESS! Account creation appears to have succeeded!")
                                
                                # Try to get account info from the page
                                try:
                                    title = page.title()
                                    print(f"   Page title: {title}")
                                    
                                    # Check for any error messages or success messages
                                    errors = page.locator('text=error', hidden=True).all_text_contents()
                                    if len(errors) > 0:
                                        print(f"   Error messages found: {errors[:3]}")
                                    else:
                                        print("   No immediate error messages detected")
                                except Exception as e:
                                    print(f"   Could not read page title/errors: {e}")
                                
                            elif "/accounts/emailsignup/" in new_url:
                                print("   Still on signup page - account creation may have failed or need retry")
                                
                            else:
                                print(f"   Redirected to unexpected location: {new_url}")
                            
                            break
                    except Exception as e:
                        continue
                        
            except Exception as e:
                print(f"   Could not find or click submit button: {e}")
            
            # Print final status
            print("\n" + "=" * 60)
            print("ACCOUNT CREATION STATUS")
            print("=" * 60)
            print(f"Final URL: {page.url}")
            print(f"Page title: {page.title()}")
            
            if page.url.startswith("https://www.instagram.com/accounts/oktfb/") or \
               "emailconfirmed" in page.url or \
               "success" in page.url:
                print("\n✓ SUCCESS! Instagram account appears to be created!")
            else:
                print("\n✗ Account creation may have failed")
                
                # Try to read any messages on the page
                try:
                    content = page.content()
                    if "error" in content.lower():
                        print("   Page contains 'error' text - likely an error occurred")
                    elif "success" in content.lower():
                        print("   Page contains 'success' text - account may be created")
                except Exception as e:
                    print(f"   Could not read page content: {e}")
            
            browser.close()
            
        except Exception as e:
            print(f"\n✗ Error during account creation: {e}")
            import traceback
            traceback.print_exc()
            browser.close()
        
        return page.url

if __name__ == "__main__":
    try:
        final_url = create_instagram_account()
        print(f"\n{'='*60}\nFINAL RESULT:\n{final_url}")
        print("=" * 60)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        import traceback
        traceback.print_exc()
