"""
Python Interview Q&A and Code Examples
Based on JD: AWS, Python, Data Engineering (4-9 yrs)
"""

PYTHON_QA = [
    {"q": "What is the difference between list and tuple in Python?",
     "a": "List is mutable (can be modified), tuple is immutable. Lists use [], tuples use (). Tuples are faster and can be used as dictionary keys; lists cannot."},
    {"q": "Explain *args and **kwargs in Python.",
     "a": "*args allows passing variable number of positional arguments (as tuple). **kwargs allows variable keyword arguments (as dict). Used for flexible function signatures."},
    {"q": "What is the difference between == and is in Python?",
     "a": "== compares values/equality. 'is' compares object identity (same memory location). Two objects can be equal (==) but not identical (is)."},
    {"q": "What are Python decorators? Give an example use case.",
     "a": "Decorators are functions that modify/enhance other functions. They wrap a function and add behavior (logging, caching, auth). Example: @staticmethod, @property, custom @log_call."},
    {"q": "Explain list comprehension vs generator expression.",
     "a": "List comprehension [...] creates full list in memory. Generator (...) yields one item at a time, memory-efficient. Use generators for large datasets."},
    {"q": "What is the GIL (Global Interpreter Lock)?",
     "a": "GIL allows only one thread to execute Python bytecode at a time. Limits CPU-bound multithreading but I/O-bound tasks can still benefit. Use multiprocessing for CPU parallelism."},
    {"q": "Difference between deep copy and shallow copy?",
     "a": "Shallow copy creates new object but references same nested objects. Deep copy recursively copies all nested objects. Use copy.deepcopy() for full independence."},
    {"q": "What are context managers? How do you create one?",
     "a": "Context managers handle setup/teardown (e.g., file open/close) via with statement. Create with __enter__ and __exit__ methods, or @contextmanager decorator."},
    {"q": "Explain Python's MRO (Method Resolution Order).",
     "a": "MRO defines order in which base classes are searched for a method. Uses C3 linearization. Check with ClassName.__mro__ or ClassName.mro()."},
    {"q": "What is the difference between __str__ and __repr__?",
     "a": "__str__ is for end-user readable output (str(), print). __repr__ is for developer/debugging, ideally unambiguous. repr() falls back to __str__ if __repr__ missing."},
]

OOPS_QA = [
    {"q": "Explain the four pillars of OOP: Encapsulation, Abstraction, Inheritance, Polymorphism.",
     "a": "Encapsulation: bundling data and methods, hiding internals. Abstraction: exposing only essential interface. Inheritance: child classes inherit from parent. Polymorphism: same interface, different implementations."},
    {"q": "What is the difference between class method, static method, and instance method?",
     "a": "Instance method: takes self, operates on instance. Class method: takes cls, operates on class (@classmethod). Static method: no self/cls, utility function (@staticmethod)."},
    {"q": "What is method overloading vs overriding?",
     "a": "Overloading: same method name, different parameters (Python uses default args or *args). Overriding: child redefines parent method with same signature."},
    {"q": "Explain super() in Python inheritance.",
     "a": "super() returns a proxy object to call parent class methods. Ensures correct MRO. Usage: super().__init__() or super(Child, self).__init__()."},
    {"q": "What are abstract base classes (ABC)?",
     "a": "ABCs define interface that subclasses must implement. Use abc.ABC and @abstractmethod. Prevents instantiation of incomplete classes."},
]

REAL_TIME_SCENARIOS = [
    {"q": "How would you design a rate limiter for an API using Python?",
     "a": "Use sliding window or token bucket. Store request timestamps in Redis or in-memory deque. Check count in last N seconds before allowing request. Return 429 if exceeded."},
    {"q": "You have a large log file (10GB). How do you find the top 10 most frequent IP addresses?",
     "a": "Stream file line-by-line, use defaultdict(int) or Counter to count IPs. For memory efficiency, use heap (heapq) to keep only top 10. Or use external sort if needed."},
    {"q": "How would you implement a caching layer for expensive database queries?",
     "a": "Use functools.lru_cache for in-process, or Redis/Memcached for distributed. Cache key = hash of query params. Set TTL. Invalidate on write. Consider cache-aside pattern."},
    {"q": "Design a system to process millions of events from a message queue (e.g., SQS).",
     "a": "Use batch receive, worker pool (multiprocessing/ThreadPoolExecutor), idempotent processing, dead-letter queue for failures. Scale workers based on queue depth."},
    {"q": "How do you handle connection pooling for database in a Python web app?",
     "a": "Use SQLAlchemy with create_engine(pool_size=10, max_overflow=20). Or psycopg2.pool. Reuse connections per request. Set pool_pre_ping=True for stale connection handling."},
]

CODE_EXAMPLES = {
    "inheritance": {
        "title": "Inheritance",
        "description": "Parent class Animal, Child class Dog inherits and overrides speak()",
        "code": """class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "Some sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name} says Woof!"

d = Dog("Buddy")
print(d.speak())
print("Parent:", super(Dog, d).speak())
""",
    },
    "encapsulation": {
        "title": "Encapsulation",
        "description": "Private attributes with getters/setters using name mangling",
        "code": """class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False

acc = BankAccount(1000)
print("Balance:", acc.get_balance())
acc.deposit(500)
print("After deposit:", acc.get_balance())
""",
    },
    "fibonacci": {
        "title": "Fibonacci",
        "description": "Generate Fibonacci sequence (iterative and recursive)",
        "code": """def fib_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)

n = 10
print(f"Fib({n}) iterative:", fib_iterative(n))
print(f"Fib({n}) recursive:", fib_recursive(n))
print("First 10:", [fib_iterative(i) for i in range(10)])
""",
    },
    "factorial": {
        "title": "Factorial",
        "description": "Calculate factorial using loop and recursion",
        "code": """def factorial_loop(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def factorial_recursive(n):
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)

n = 5
print(f"{n}! =", factorial_loop(n))
print(f"{n}! (recursive) =", factorial_recursive(n))
""",
    },
    "leap_year": {
        "title": "Leap Year",
        "description": "Check if a year is leap year (divisible by 4, 100, 400 rules)",
        "code": """def is_leap_year(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False

years = [2000, 2024, 1900, 2023]
for y in years:
    print(f"{y}: {'Leap' if is_leap_year(y) else 'Not leap'}")
""",
    },
    "prime_number": {
        "title": "Prime Number",
        "description": "Check if number is prime and list primes up to N",
        "code": """def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def primes_up_to(n):
    return [i for i in range(2, n+1) if is_prime(i)]

print("Is 17 prime?", is_prime(17))
print("Is 20 prime?", is_prime(20))
print("Primes up to 30:", primes_up_to(30))
""",
    },
    "armstrong": {
        "title": "Armstrong Number",
        "description": "Check if number equals sum of its digits raised to power of digit count",
        "code": """def is_armstrong(n):
    s = str(n)
    power = len(s)
    return n == sum(int(d)**power for d in s)

nums = [153, 370, 371, 407, 123]
for n in nums:
    print(f"{n}: {'Armstrong' if is_armstrong(n) else 'Not Armstrong'}")
""",
    },
    "class_basics": {
        "title": "Class Basics",
        "description": "Class with constructor, instance methods, and class variable",
        "code": """class Employee:
    company = "TechCorp"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def get_info(self):
        return f"{self.name} at {self.company} earns {self.salary}"

    @classmethod
    def from_string(cls, s):
        name, sal = s.split("-")
        return cls(name, int(sal))

e = Employee("Alice", 50000)
print(e.get_info())
e2 = Employee.from_string("Bob-60000")
print(e2.get_info())
""",
    },
    "polymorphism": {
        "title": "Polymorphism",
        "description": "Same method name, different behavior in different classes",
        "code": """class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w, self.h = w, h
    def area(self):
        return self.w * self.h

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14159 * self.r ** 2

shapes = [Rectangle(4, 5), Circle(3)]
for s in shapes:
    print(f"{type(s).__name__} area:", s.area())
""",
    },
    "decorator": {
        "title": "Decorator",
        "description": "Custom decorator for timing function execution",
        "code": """import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        elapsed = time.time() - start
        print(f"{func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timer
def slow_sum(n):
    return sum(range(n))

print("Result:", slow_sum(1000000))
""",
    },
}
