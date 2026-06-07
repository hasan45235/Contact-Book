contacts = {}


print("1. Add\n2. Search\n3. Show All\n4. Exit")


inp = int(input("Choose Option: "))


def addingContact():
    contactName = input("Enter Person Name: ")
    contactNo = input("Enter Contact No: ")
    contacts[contactName] = contactNo
    print(contacts)

def searchingContact():
    contactKey = input("Enter person name: ")
    print(contacts.get(contactKey))

def matchInp(num):
  match num:
    case 1:
        addingContact()
        num = int(input("Choose Option: "))
    case 2:
        searchingContact()
        num = int(input("Choose Option: "))
    case 3:
        print("Show All")
        num = int(input("Choose Option: "))
    case _ :
        print("Exit Done")
            

while 1 <= inp <= 3:
    matchInp(inp)
else:
    print("Exit Done")     

  