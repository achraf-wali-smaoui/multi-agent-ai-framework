from agent_framework import Evidence, combine

packets = [Evidence("visual", 100, 0.8, 0.9), Evidence("context", 99, 0.3, 0.6),
           Evidence("old", 30, -0.7, 0.5)]
print(combine(packets, now=100, max_age=10))
