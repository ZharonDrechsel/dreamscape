import inspect
PROCESS = { "process_first_allocation":  {"step_one": {"process": 'request_account_name', 'continue': 'step_two', 'reference': 'name'},
                                     'step_two': {'process': 'request_frequency', 'continue': 'step_three', 'reference': 'frequency'},
                                    'step_three': {'process': 'request_amount', 'continue': 'step_four', 'reference': 'amount'},
                                     'step_four': {'process': 'request_necessity', 'continue': None, 'reference': 'necessity'}}}


class Coordinator:
   
    _tcu = 0
    
    def __init__(self, communication_log):

        self.department_communications = communication_log # stores current dialoges / pending implemntation
        
        self.job = None 
        self.processing = None 

        self.pending_action = None
        self.reference_files = None
        self.file_name = None
        self.process = None
        self.pending_data = {}
        self.process_log = {}
        self.message_log = {}

        self.end_of_process= len(self.process_log)       

    def configure(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)    
        if 'process_log' in kwargs:
            self.end_of_process = len(self.process_log)
            print(f"created end of process   {self.end_of_process}")

#         Identity information: Who initiated the transaction (user IDs, roles, IP addresses)
# Temporal data: Precise timestamps (preferably in UTC with millisecond precision)
# Action details: The specific operation performed and affected resources
# Transaction parameters: Amount, currency, accounts involved, etc.
# System state: Application state before and after the transaction
# Authorization context: What permissions allowed the transaction
# Reference data: Transaction IDs, request IDs, and correlation IDs for tracing across services



class Interaction:
    def __init__(self, event_id, timestamp, actor_id, actor,
                 interactive_state, department_id, department,
                 activities, resource, resource_id, context, 
                 previous_state, end_state,
                 ):
        self.event_id = event_id
        self.timestamp = timestamp
        self.actor_id = actor_id
        self.actor = actor
        self.interactive_state = interactive_state
        self.department_id = department_id
        self.deparmtent = department
        self.activities = activities 
        self.resource = resource
        self.resourc_id = resource_id
        self.context = context
        self.previous_state = previous_state
        self.end_state = end_state


    def __str__(self):
        return f"{self.event_id}"

    def update_process(self):
        self._tcu += 1
        self.processing = self.process_log[self._tcu]     

    def _mark_last(self):
        self.end_of_process=len(self.process_log)

class ContextCoordinator:
    def __init__(self, job = None):

        self.situational_context = {}
        self.job = job
        self.log = None
        self.reference = None
        self.request = None
        tcu = 0
        self.orders = {}


class Sender:
    """
    Currentl the Sender class represents the speakers intentions and stores an interactno for from the speaker
    """
    def __init__(self, message, encoding, channel = None ):

        self.message = message
        self.encoding  = encoding
        self.channel = channel
        
        self.context = None

class Receiver:
    def __init__(self, message, encoding, medium = None):

        self.message = message
        self.encoding = encoding
        self.medium = medium


        


# class Router:
#     def __init__(self):
#         # Build a map of allowed methods at initialization
#         self.routes = self._discover_routes()

#     def _discover_routes(self):
#         routes = {}
#         # Get all methods of this instance
#         for name, method in inspect.getmembers(self, predicate=inspect.ismethod):
#             # Only register methods starting with 'route_'
#             if name.startswith("route_"):
#                 route_name = name[6:]  # remove 'route_' prefix
#                 routes[route_name] = method
#         return routes

#     # Example route methods
#     def route_hello(self, user):
#         return f"Hello, {user}!"

#     def route_add(self, a, b):
#         return a + b

#     def route_status(self):
#         return {"status": "OK"}

#     # Public method to handle requests
#     def handle_request(self, route_name, *args, **kwargs):
#         if route_name in self.routes:
#             try:
#                 return self.routes[route_name](*args, **kwargs)
#             except TypeError as e:
#                 return {"error": f"Invalid arguments: {e}"}
#         else:
#             return {"error": f"Route '{route_name}' not found"}

# # Example usage
# router = Router()

# print(router.handle_request("hello", "Alice"))   # ✅ Hello, Alice!
# print(router.handle_request("add", 5, 7))        # ✅ 12
# print(router.handle_request("status"))           # ✅ {'status': 'OK'}
# print(router.handle_request("delete"))           # ❌ Route not found
# Why This Is Safe
# Prefix Filtering
# Only methods starting with route_ are exposed — prevents accidental access to internal methods.

# Pre-Built Route Map
# Routes are discovered once at initialization, not on every request (better performance).

# Error Handling
# If arguments don’t match, it returns a clean error instead of crashing.

# No eval or exec
# Avoids dangerous dynamic code execution.

# How It Works
# inspect.getmembers(self, predicate=inspect.ismethod)
# Finds all bound methods of the instance.
# Filters by naming convention (route_).
# Stores them in a dictionary for O(1) lookup.
# handle_request() looks up and calls the method dynamically.





# #====================================


# ## for api documentation


# import inspect

# class Router:
#     def __init__(self):
#         # Build a map of allowed methods and docs at initialization
#         self.routes = self._discover_routes()

#     def _discover_routes(self):
#         routes = {}
#         for name, method in inspect.getmembers(self, predicate=inspect.ismethod):
#             if name.startswith("route_"):
#                 route_name = name[6:]  # remove 'route_' prefix
#                 routes[route_name] = {
#                     "func": method,
#                     "doc": inspect.getdoc(method) or "No documentation available."
#                 }
#         return routes

#     # Example route methods
#     def route_hello(self, user):
#         """Greets the user by name.
        
#         Args:
#             user (str): The name of the user.
#         Returns:
#             str: Greeting message.
#         """
#         return f"Hello, {user}!"

#     def route_add(self, a, b):
#         """Adds two numbers.
        
#         Args:
#             a (int or float): First number.
#             b (int or float): Second number.
#         Returns:
#             int or float: Sum of the two numbers.
#         """
#         return a + b

#     def route_status(self):
#         """Returns the current system status."""
#         return {"status": "OK"}

#     # Public method to handle requests
#     def handle_request(self, route_name, *args, **kwargs):
#         route = self.routes.get(route_name)
#         if route:
#             try:
#                 return route["func"](*args, **kwargs)
#             except TypeError as e:
#                 return {"error": f"Invalid arguments: {e}"}
#         else:
#             return {"error": f"Route '{route_name}' not found"}

#     # Public method to get API documentation
#     def get_api_docs(self):
#         """Returns a dictionary of available routes and their documentation."""
#         return {name: data["doc"] for name, data in self.routes.items()}


# # Example usage
# router = Router()

# # Call routes
# print(router.handle_request("hello", "Alice"))   # ✅ Hello, Alice!
# print(router.handle_request("add", 5, 7))        # ✅ 12
# print(router.handle_request("status"))           # ✅ {'status': 'OK'}

# # Get API documentation
# print("\nAPI Documentation:")
# for route, doc in router.get_api_docs().items():
#     print(f"- {route}: {doc}")













