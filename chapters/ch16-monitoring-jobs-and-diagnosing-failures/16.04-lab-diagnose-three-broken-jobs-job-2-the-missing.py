# Chapter 16: Monitoring Jobs and Diagnosing Failures
# Section: Lab 16: Diagnose three broken jobs > Job 2: The missing library

%pip install rapidfuzz
from rapidfuzz import fuzz
print(fuzz.ratio("Downtown", "Down town"))
