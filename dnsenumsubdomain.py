# importing socket libraries 
import socket

# importing  DNS resolver libraries ( DNS Python)  
import  dns.resolver  # pip install dnspython

#setting variable 
target  = "example.com" # target doamin name 

# dns resoluton DNS name =>>>  IP address
ip = socket.gethostbyname(target) 
print(f"[+] {target} -> {ip}")

# print the targets DNS record type 
for rtype in  ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA"]:
    # Error handling based on for loop
    try:
        for ans in dns.resolver.resolve(target, rtype):
            print(f"[{rtype}] {ans}")
    
    # pas next eror handlng no other condition to pass
    except Exception:
        pass


# subdomain brute-force

def brute_subdomains(domain, wordlist_path):

    # creating a found subdomains List 
    found = []

    # opent he word file to read subdomains
    with open(wordlist_path) as f:
        subdomains = [l.strip() for l in f]

    # looping through  subdomains
    for sub in subdomains:
        # printing Found sub domain through concatenation
        host = f"{sub}.{domain}"
        try:
            # getting domain name ip address
            ip = socket.gethostbyname(host)

            #Print output  
            print(f"[+] {host} -> {ip}")
            found.append((host, ip))
        #perform this if the socket conecctin has gieerror
        except socket.gaierror:
            pass
    return found # complete loop

#using the function
brute_subdomains("example.com", "subdomains.txt")