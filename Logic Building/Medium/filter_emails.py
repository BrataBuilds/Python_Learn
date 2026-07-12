def fun(s):
    # return True if s is a valid email, else return False
    valid = True
    if '@' not in s:
        valid = False
    if "." not in s:
        valid = False
    username = s.split("@")[0]
    website = s[len(username)+1:(s.find("."))]
    ext = s.split(".")[1]
    import string
    user_list  = list(string.ascii_letters)+list((string.digits))+(["-","_"])
    web_list  = list(string.ascii_letters)+list((string.digits))
    ext_lit = list(string.ascii_letters)
    if len(ext) >3:
        valid = False
    
    for i in username:
        if i not in user_list:
            valid = False
    for i in website:
        if i not in web_list:
            valid = False
    for i in ext:
        if i not in ext_lit:
            valid = False
    return valid
    
    

def filter_mail(emails):
    return list(filter(fun, emails))

if __name__ == '__main__':
    # n = int(input())
    n = 1
    emails = ['brian-23@hackerrank.com', 'britts_54@hackerrank.com', 'lara@hackerrank.com']
    

filtered_emails = filter_mail(emails)
filtered_emails.sort()
print(filtered_emails)