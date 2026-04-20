# portnames = ["PAN", "AMS", "CAS", "NYC", "HEL"]
 
# def permutations(route, ports):
#     # Write your recursive code here
    
#     # Print the port names in route when the recursion terminates
#     print(' '.join([portnames[i] for i in route]))


# # This will start the recursion with 0 ("PAN") as the first stop
# permutations([0], list(range(1, len(portnames))))

# portnames = ["PAN", "AMS", "CAS", "NYC", "HEL"]
 
# def permutations(ports, available):
#     size = len(available)
#     if size == 1:
#         print(portnames[0] + ' '  + ' '.join([portnames[i] for i in ports]))
#         return
#     for i in range(size):
#         permutations(ports, available[1:])
#         if size % 2 == 1:
#             ports[0], ports[size-1] = ports[size-1], ports[0]
#         else:
#             ports[i], ports[size-1] = ports[size-1], ports[i]

# ports = list(range(1, len(portnames)))
# permutations(ports, ports)

# https://www.geeksforgeeks.org/python/generate-all-the-permutation-of-a-list-in-python/

# portnames = ["PAN", "AMS", "CAS", "NYC", "HEL"]
 
# def permutations(route, ports):
#     # Write your recursive code here
    
#     # Print the port names in route when the recursion terminates
#     print(' '.join([portnames[i] for i in route]))


# # This will start the recursion with 0 ("PAN") as the first stop
# permutations([0], list(range(1, len(portnames))))

# Backtracking method

# def permute(arr):
#     if len(arr) == 0:
#         return []
#     if len(arr) == 1:
#         return [arr]
#     res = []
#     for i in range(len(arr)):
#         elem = arr[i]
#         rem = arr[:i] + arr[i+1:]
#         for p in permute(rem):
#             res.append([elem] + p)
#     return res

# s = {1, 2, 3}
# for p in permute(list(s)):
#     print(tuple(p))

# portnames = ["PAN", "AMS", "CAS", "NYC", "HEL"]
 
# def permutations(route, ports):
#     if len(ports) == 0:
#         print(' '.join([portnames[i] for i in route]))
#     else:
#         for i in range(len(ports)):
#             new_ports = ports[:i] + ports[i + 1:]
#             for p in new_ports:
#                 route.append(p)
#                 permutations(route, new_ports)

# # This will start the recursion with 0 ("PAN") as the first stop
# permutations([0], list(range(1, len(portnames))))


# portnames = ["PAN", "AMS", "CAS", "NYC", "HEL"]
 
# def permutations(route: list[int], ports: list[int]):
#     print("called")
#     if len(ports) == 0:
#         print(' '.join([portnames[i] for i in route]))
#     else:
#         for i, port in enumerate(ports):
#             route.append(port)
#             # new_ports = ports[:i]+ports[i+1:]
#             ports.pop(i)
#             permutations(route, ports)

# # This will start the recursion with 0 ("PAN") as the first stop
# permutations([0], list(range(1, len(portnames))))

# def permute(s):

#     out = []

#     if len(s) == 1:
#         out = [s]
#     else:
#         for i,let in enumerate(s):
#             for perm in permute(s[:i]+s[i+1:]):
#                 out += [let+perm]
#     return out

# portnames = ["PAN", "AMS", "CAS", "NYC", "HEL"]

# def permutations(route: list[int], ports: list[int]) -> list[int]:
#     print("called")

#     out_route = [s for s in route]

#     if len(ports) == 1:
#         out_route.append(ports[0])
#         print(out_route)
#         print(' '.join([portnames[i] for i in out_route]))
#     else:
#         for j, port in enumerate(ports):
#             remaining_ports = ports[:j]+ports[j+1:]
#             for perm in permutations(out_route, remaining_ports):
#                 out_route += [port + perm]
#     return out_route

# # This will start the recursion with 0 ("PAN") as the first stop
# permutations([0], list(range(1, len(portnames))))

# MY SOLUTION

# portnames = ["PAN", "AMS", "CAS", "NYC", "HEL"]

# def permutations(route: list[int], ports: list[int]):
#     def permute(arr):
#         if len(arr) == 0:
#             return []
#         if len(arr) == 1:
#             return [arr]
#         res = []
#         for i in range(len(arr)):
#             elem = arr[i]
#             rem = arr[:i] + arr[i+1:]
#             for p in permute(rem):
#                 res.append([elem] + p)
#         return res
    
#     for res in permute(ports):
#         print(portnames[route[0]] + ' ' + ' '.join([portnames[i] for i in res]))

# # This will start the recursion with 0 ("PAN") as the first stop
# permutations([0], list(range(1, len(portnames))))

# EXAMPLE SOLUTION

portnames = ["PAN", "AMS", "CAS", "NYC", "HEL"]

def permutations(route, ports):
    if len(ports) < 1:
        print(' '.join([portnames[i] for i in route]))
    else:
        for i in range(len(ports)):
            permutations(route+[ports[i]], ports[:i]+ports[i+1:])
 
permutations([0], list(range(1, len(portnames))))