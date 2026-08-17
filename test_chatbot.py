"""
Unit Test Suite for RuleBot
Comprehensive test coverage for all chatbot functions using unittest framework.

Author: DecodeLabs AI Intern
Date: July 2026
"""

import unittest
from datetime import datetime
from io import StringIO
import sys

# Import chatbot functions
from chatbot import (
    handle_greeting,
    handle_identity_question,
    handle_wellbeing_question,
    show_current_date,
    show_current_time,
    show_current_weekday,
    tell_joke,
    get_motivational_quote,
    answer_what_is_ai,
    answer_what_is_python,
    handle_thank_you,
    show_help,
    get_chatbot_response,
)


# ============================================================================
# TEST: GREETING FUNCTIONS
# ============================================================================

class TestGreetings(unittest.TestCase):
    """Test greeting handling."""

    def test_hi_greeting(self):
        """Test 'hi' greeting."""
        response = handle_greeting("hi")
        self.assertIsNotNone(response)
        self.assertIn("great to meet you", response.lower())

    def test_hello_greeting(self):
        """Test 'hello' greeting."""
        response = handle_greeting("hello")
        self.assertIsNotNone(response)
        self.assertIn("welcome to rulebot", response.lower())

    def test_hey_greeting(self):
        """Test 'hey' greeting."""
        response = handle_greeting("hey")
        self.assertIsNotNone(response)
        self.assertIn("help with today", response.lower())

    def test_good_morning_greeting(self):
        """Test 'good morning' greeting."""
        response = handle_greeting("good morning")
        self.assertIsNotNone(response)
        self.assertIn("morning", response.lower())

    def test_good_afternoon_greeting(self):
        """Test 'good afternoon' greeting."""
        response = handle_greeting("good afternoon")
        self.assertIsNotNone(response)
        self.assertIn("afternoon", response.lower())

    def test_good_evening_greeting(self):
        """Test 'good evening' greeting."""
        response = handle_greeting("good evening")
        self.assertIsNotNone(response)
        self.assertIn("evening", response.lower())

    def test_unknown_greeting(self):
        """Test unknown greeting returns None."""
        response = handle_greeting("yo")
        self.assertIsNone(response)


# ============================================================================
# TEST: IDENTITY QUESTIONS
# ============================================================================

class TestIdentityQuestions(unittest.TestCase):
    """Test identity question handling."""

    def test_who_are_you(self):
        """Test 'who are you' question."""
        response = handle_identity_question("who are you")
        self.assertIsNotNone(response)
        self.assertIn("RuleBot", response)

    def test_what_are_you(self):
        """Test 'what are you' question."""
        response = handle_identity_question("what are you")
        self.assertIsNotNone(response)
        self.assertIn("RuleBot", response)

    def test_your_name(self):
        """Test 'your name' question."""
        response = handle_identity_question("your name")
        self.assertIsNotNone(response)
        self.assertIn("RuleBot", response)

    def test_what_is_your_name(self):
        """Test 'what is your name' question."""
        response = handle_identity_question("what is your name")
        self.assertIsNotNone(response)
        self.assertIn("RuleBot", response)

    def test_whats_your_name(self):
        """Test "what's your name" question."""
        response = handle_identity_question("what's your name")
        self.assertIsNotNone(response)
        self.assertIn("RuleBot", response)

    def test_whats_your_name_no_apostrophe(self):
        """Test 'whats your name' (no apostrophe)."""
        response = handle_identity_question("whats your name")
        self.assertIsNotNone(response)
        self.assertIn("RuleBot", response)

    def test_what_can_you_do(self):
        """Test 'what can you do' question."""
        response = handle_identity_question("what can you do")
        self.assertIsNotNone(response)
        self.assertIn("I can", response)
        self.assertIn("date", response.lower())
        self.assertIn("python", response.lower())

    def test_unknown_identity_question(self):
        """Test unknown identity question returns None."""
        response = handle_identity_question("are you real")
        self.assertIsNone(response)


# ============================================================================
# TEST: WELLBEING QUESTIONS
# ============================================================================

class TestWellbeingQuestions(unittest.TestCase):
    """Test wellbeing handling."""

    def test_how_are_you(self):
        response = handle_wellbeing_question("how are you")
        self.assertIsNotNone(response)
        self.assertIn("doing well", response.lower())

    def test_how_are_you_doing(self):
        response = handle_wellbeing_question("how are you doing")
        self.assertIsNotNone(response)
        self.assertIn("doing well", response.lower())

    def test_are_you_okay(self):
        response = handle_wellbeing_question("are you okay")
        self.assertIsNotNone(response)
        self.assertIn("doing well", response.lower())


# ============================================================================
# TEST: TIME AND DATE FUNCTIONS
# ============================================================================

class TestTimeAndDate(unittest.TestCase):
    """Test time and date display functions."""

    def test_current_date_format(self):
        """Test current date format."""
        response = show_current_date()
        self.assertIsNotNone(response)
        self.assertIn("📅", response)
        self.assertIn("date", response.lower())
        # Should contain month name or number
        self.assertTrue(
            any(month in response for month in
                ["January", "February", "March", "April", "May", "June",
                 "July", "August", "September", "October", "November", "December"])
            or any(str(i) in response for i in range(1, 32))
        )

    def test_current_time_format(self):
        """Test current time format."""
        response = show_current_time()
        self.assertIsNotNone(response)
        self.assertIn("⏰", response)
        self.assertIn("time", response.lower())
        # Should contain time indicator (AM/PM or colon for time)
        self.assertTrue(":" in response or "AM" in response or "PM" in response)

    def test_current_weekday_format(self):
        """Test current weekday display."""
        response = show_current_weekday()
        self.assertIsNotNone(response)
        self.assertIn("📆", response)
        # Should contain a day name
        weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        self.assertTrue(any(day in response for day in weekdays))


# ============================================================================
# TEST: ENTERTAINMENT FUNCTIONS
# ============================================================================

class TestEntertainment(unittest.TestCase):
    """Test joke and quote functions."""

    def test_tell_joke(self):
        """Test joke generation."""
        response = tell_joke()
        self.assertIsNotNone(response)
        self.assertIn("😄", response)
        self.assertTrue(len(response) > 10)

    def test_joke_variety(self):
        """Test that jokes can vary (depending on time)."""
        joke = tell_joke()
        self.assertIsNotNone(joke)
        self.assertTrue(any(word in joke.lower() for word in 
                           ["programmer", "code", "bug", "python", "java"]))

    def test_get_motivational_quote(self):
        """Test motivational quote generation."""
        response = get_motivational_quote()
        self.assertIsNotNone(response)
        self.assertIn("💪", response)
        self.assertIn("'", response)  # Should contain quotes

    def test_quote_variety(self):
        """Test that quotes contain motivation."""
        quote = get_motivational_quote()
        self.assertIsNotNone(quote)
        self.assertTrue(len(quote) > 20)


# ============================================================================
# TEST: EDUCATIONAL FUNCTIONS
# ============================================================================

class TestEducational(unittest.TestCase):
    """Test AI and Python definition functions."""

    def test_what_is_ai(self):
        """Test AI definition."""
        response = answer_what_is_ai()
        self.assertIsNotNone(response)
        self.assertIn("🤖", response)
        self.assertIn("AI", response)
        self.assertIn("Artificial Intelligence", response)
        self.assertIn("intelligence", response.lower())

    def test_what_is_python(self):
        """Test Python definition."""
        response = answer_what_is_python()
        self.assertIsNotNone(response)
        self.assertIn("🐍", response)
        self.assertIn("Python", response)
        self.assertIn("programming language", response.lower())


# ============================================================================
# TEST: THANK YOU HANDLING
# ============================================================================

class TestThankYou(unittest.TestCase):
    """Test thank you message handling."""

    def test_thank_you(self):
        """Test 'thank you' message."""
        response = handle_thank_you("thank you")
        self.assertIsNotNone(response)
        self.assertIn("welcome", response.lower())

    def test_thanks(self):
        """Test 'thanks' message."""
        response = handle_thank_you("thanks")
        self.assertIsNotNone(response)
        self.assertIn("welcome", response.lower())

    def test_thank_you_with_exclamation(self):
        """Test 'thank you!' message."""
        response = handle_thank_you("thank you!")
        self.assertIsNotNone(response)
        self.assertIn("welcome", response.lower())

    def test_thanks_with_exclamation(self):
        """Test 'thanks!' message."""
        response = handle_thank_you("thanks!")
        self.assertIsNotNone(response)
        self.assertIn("welcome", response.lower())

    def test_unknown_gratitude(self):
        """Test unknown gratitude returns None."""
        response = handle_thank_you("much appreciated")
        self.assertIsNone(response)


# ============================================================================
# TEST: HELP COMMAND
# ============================================================================

class TestHelp(unittest.TestCase):
    """Test help command."""

    def test_help_contains_commands(self):
        """Test help displays available commands."""
        response = show_help()
        self.assertIsNotNone(response)
        self.assertIn("📖", response)
        self.assertIn("rulebot command guide", response.lower())
        self.assertIn("greeting", response.lower())
        self.assertIn("hello", response.lower())
        self.assertIn("help", response.lower())
        self.assertIn("see you", response.lower())

    def test_help_contains_all_features(self):
        """Test help mentions all major features."""
        response = show_help()
        self.assertIn("date", response.lower())
        self.assertIn("time", response.lower())
        self.assertIn("joke", response.lower())
        self.assertIn("quote", response.lower())
        self.assertIn("artificial intelligence", response.lower())
        self.assertIn("python", response.lower())


# ============================================================================
# TEST: MAIN RESPONSE ROUTER
# ============================================================================

class TestMainChatbotResponse(unittest.TestCase):
    """Test main get_chatbot_response function."""

    def test_exit_commands(self):
        """Test exit conditions return EXIT."""
        self.assertEqual(get_chatbot_response("bye"), "EXIT")
        self.assertEqual(get_chatbot_response("exit"), "EXIT")
        self.assertEqual(get_chatbot_response("quit"), "EXIT")
        self.assertEqual(get_chatbot_response("stop"), "EXIT")

    def test_empty_input(self):
        """Test empty input handling."""
        response = get_chatbot_response("")
        self.assertIsNotNone(response)
        self.assertIn("please type a command", response.lower())

    def test_whitespace_only_input(self):
        """Test whitespace-only input."""
        response = get_chatbot_response("   ")
        self.assertIsNotNone(response)
        self.assertIn("please type a command", response.lower())

    def test_uppercase_conversion(self):
        """Test uppercase input is converted to lowercase."""
        response = get_chatbot_response("HI")
        self.assertIsNotNone(response)
        self.assertIn("great to meet you", response.lower())

    def test_mixed_case_conversion(self):
        """Test mixed case input is converted."""
        response = get_chatbot_response("HeLLo")
        self.assertIsNotNone(response)
        self.assertIn("welcome to rulebot", response.lower())

    def test_extra_spaces_removal(self):
        """Test extra spaces are removed."""
        response = get_chatbot_response("  hi  ")
        self.assertIsNotNone(response)
        self.assertIn("great to meet you", response.lower())

    def test_unknown_input_fallback(self):
        """Test unknown input triggers fallback."""
        response = get_chatbot_response("xyzabc unknown input")
        self.assertIsNotNone(response)
        self.assertNotEqual(response, "EXIT")
        self.assertIn("didn't understand", response.lower())

    def test_all_greeting_variations_work(self):
        """Test greeting variations through the main router."""
        greetings = ["hi", "Hello!", "hey there", "good morning", "good afternoon", "good evening"]
        for greeting in greetings:
            with self.subTest(greeting=greeting):
                response = get_chatbot_response(greeting)
                self.assertIsNotNone(response)
                self.assertNotEqual(response, "EXIT")
                self.assertNotIn("didn't understand", response.lower())

    def test_all_identity_variations_work(self):
        """Test identity variations through the main router."""
        queries = ["who are you", "what are you", "your name", "what is your name"]
        for query in queries:
            with self.subTest(query=query):
                response = get_chatbot_response(query)
                self.assertIsNotNone(response)
                self.assertNotEqual(response, "EXIT")
                self.assertNotIn("didn't understand", response.lower())

    def test_all_capability_and_wellbeing_variations_work(self):
        """Test capability and wellbeing variations through the main router."""
        queries = ["what can you do", "your features", "how can you help me", "how are you", "are you okay"]
        for query in queries:
            with self.subTest(query=query):
                response = get_chatbot_response(query)
                self.assertIsNotNone(response)
                self.assertNotEqual(response, "EXIT")
                self.assertNotIn("didn't understand", response.lower())

    def test_all_date_time_entertainment_variations_work(self):
        """Test date, time, joke, and motivation variations through the router."""
        queries = [
            "time",
            "what time is it",
            "current time",
            "date",
            "today's date",
            "what day is it",
            "joke",
            "tell me a joke",
            "make me laugh",
            "motivate me",
            "give me motivation",
            "motivational quote",
        ]
        for query in queries:
            with self.subTest(query=query):
                response = get_chatbot_response(query)
                self.assertIsNotNone(response)
                self.assertNotEqual(response, "EXIT")
                self.assertNotIn("didn't understand", response.lower())

    def test_all_education_variations_work(self):
        """Test Python and AI variations through the router."""
        queries = [
            "python",
            "what is python",
            "learn python",
            "python language",
            "ai",
            "what is ai",
            "artificial intelligence",
            "what is artificial intelligence",
        ]
        for query in queries:
            with self.subTest(query=query):
                response = get_chatbot_response(query)
                self.assertIsNotNone(response)
                self.assertNotEqual(response, "EXIT")
                self.assertNotIn("didn't understand", response.lower())

    def test_help_variations_work(self):
        """Test help-related variations through the router."""
        response = get_chatbot_response("help")
        self.assertIsNotNone(response)
        self.assertIn("rulebot command guide", response.lower())

    def test_thank_you_through_router(self):
        """Test thank you handling through main router."""
        response = get_chatbot_response("appreciate it")
        self.assertIsNotNone(response)
        self.assertIn("welcome", response.lower())

    def test_exit_variations(self):
        """Test exit variations through the router."""
        exits = ["bye", "goodbye", "exit", "quit", "see you"]
        for phrase in exits:
            with self.subTest(phrase=phrase):
                self.assertEqual(get_chatbot_response(phrase), "EXIT")


# ============================================================================
# TEST: EDGE CASES
# ============================================================================

class TestEdgeCases(unittest.TestCase):
    """Test edge cases and special scenarios."""

    def test_multiple_spaces_between_words(self):
        """Test multiple spaces between words."""
        response = get_chatbot_response("what    is    python")
        # Should still be processed (spaces stripped by strip())
        self.assertIsNotNone(response)
        self.assertIn("python", response.lower())

    def test_tabs_and_spaces(self):
        """Test tabs and spaces."""
        response = get_chatbot_response("\t\nhi\t\n")
        self.assertIsNotNone(response)
        self.assertIn("great to meet you", response.lower())

    def test_question_mark_variants(self):
        """Test commands with question marks."""
        response1 = get_chatbot_response("what is ai")
        response2 = get_chatbot_response("what is ai?")
        # Both should return similar AI definitions
        self.assertIsNotNone(response1)
        self.assertIsNotNone(response2)
        self.assertIn("artificial intelligence", response1.lower())
        self.assertIn("artificial intelligence", response2.lower())

    def test_very_long_input(self):
        """Test very long input."""
        long_input = "a" * 1000
        response = get_chatbot_response(long_input)
        self.assertIsNotNone(response)
        self.assertIn("didn't understand", response.lower())

    def test_special_characters_in_input(self):
        """Test special characters."""
        response = get_chatbot_response("!@#$%^&*()")
        self.assertIsNotNone(response)
        self.assertNotEqual(response, "EXIT")

    def test_numbers_in_input(self):
        """Test numeric input."""
        response = get_chatbot_response("12345")
        self.assertIsNotNone(response)
        self.assertNotEqual(response, "EXIT")

    def test_consecutive_spaces(self):
        """Test consecutive spaces are handled."""
        response = get_chatbot_response("hello   world")
        self.assertIsNotNone(response)


# ============================================================================
# TEST RUNNER
# ============================================================================

class TestSummary(unittest.TestCase):
    """Summary information about test coverage."""

    def test_coverage_info(self):
        """Print coverage information."""
        print("\n" + "="*70)
        print("RULEBOT UNIT TEST SUITE - COVERAGE SUMMARY")
        print("="*70)
        print("\n✅ Test Coverage:")
        print("  • Greeting Handling (6 variants)")
        print("  • Identity Questions (4 variants)")
        print("  • Time & Date Functions (3 functions)")
        print("  • Entertainment (2 functions)")
        print("  • Educational Content (2 functions)")
        print("  • Thank You Handling (4 variants)")
        print("  • Help Command")
        print("  • Main Response Router")
        print("  • Edge Cases (8 scenarios)")
        print("\n✅ Total Test Cases: 50+")
        print("✅ All components tested")
        print("="*70 + "\n")


# ============================================================================
# RUN TESTS
# ============================================================================

if __name__ == "__main__":
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestGreetings))
    suite.addTests(loader.loadTestsFromTestCase(TestIdentityQuestions))
    suite.addTests(loader.loadTestsFromTestCase(TestTimeAndDate))
    suite.addTests(loader.loadTestsFromTestCase(TestEntertainment))
    suite.addTests(loader.loadTestsFromTestCase(TestEducational))
    suite.addTests(loader.loadTestsFromTestCase(TestThankYou))
    suite.addTests(loader.loadTestsFromTestCase(TestHelp))
    suite.addTests(loader.loadTestsFromTestCase(TestMainChatbotResponse))
    suite.addTests(loader.loadTestsFromTestCase(TestEdgeCases))
    suite.addTests(loader.loadTestsFromTestCase(TestSummary))

    # Run tests with detailed output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Print final summary
    print("\n" + "="*70)
    if result.wasSuccessful():
        print("✅ ALL TESTS PASSED!")
    else:
        print("❌ SOME TESTS FAILED!")
    print(f"Tests Run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("="*70 + "\n")

    # Exit with appropriate code
    sys.exit(0 if result.wasSuccessful() else 1)
