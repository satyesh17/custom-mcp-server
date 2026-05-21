# Day 4 Production Bugs

## Bug 1: Geocoding disambiguation
Open-Meteo returned "Bangalore Town, Pakistan" instead of Bengaluru, India.

## Bug 2: Calculator natural-language confusion  
LLM passed expressions like "Bangalore population * 24" to the calculator.

## Bug 3: Partial hallucination
Agent invented "14,772,000" population but disclaimed 2047 forecast.

## Bug 4: Tool format hallucination
Llama 3.1 8B occasionally emitted `<function=name>{}` instead of valid JSON.
