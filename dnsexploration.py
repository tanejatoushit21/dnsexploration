import socket
import dns
import dns.resolver


def ReverseDns(ip):
    try:
        x = socket.gethostbyaddr(ip)
    except:
        return

    print(x)


def Dnsreq(domain):
    try:
        # This 'request' is the container (the Answer object)
        request = dns.resolver.resolve(domain, "A")
        
        # Loop through each answer INSIDE the container
        for ip_address in request:
            # Print the domain and the actual IP address
            print(f"[*] Found: {domain} -> {ip_address.to_text()}")
            
    except:
        return
                





def subdomainsearch(domain,dictionary,nums):
    for words in dictionary:
        subdomain = words +"."+ domain
        Dnsreq(subdomain)
        if nums :
            for i in range(0,10):
                subdomain = words + str(i) +"."+ domain
                Dnsreq(subdomain)                    









domain = "google.com"
d = "subdomain.txt"
dictionary =[]
with open(d,"r") as f:
    dictionary = f.read().splitlines()


subdomainsearch(domain,dictionary,True)






