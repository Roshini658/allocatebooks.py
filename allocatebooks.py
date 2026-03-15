def allocate_books_max(books,students):# "Allocate books so that minimum pages is maximum" optimal code using "Binary Search"
    if students>len(books):#if students more than books
        return -1#not possible
    low=max(books)#minimum pages a student must read
    high=sum(books)#maximum pages if one student reads all
    ans=-1#store answer
    while low<=high:#binary search loop
        mid=(low+high)//2#try middle value of pages
        count=1#first student
        total=0#pages assigned to current student
        for b in books:#check every book
            if total+b>mid:#if pages exceed limit
                count+=1#assign to next student
                total=b#start pages for new student
            else:#if within limit
                total+=b#add book pages
        if count<=students:#if books allocated within students
            ans=mid#store this pages value
            low=mid+1#try larger pages
        else:#if students required more
            high=mid-1#decrease pages
    return ans#return maximum possible pages
books=[12,34,67,90]#pages in books
students=2#number of students
print(allocate_books_max(books,students))#print answer
