
#1
def restaurant_banner(original_func):
    def wrapper():
        print("RESTAURANT OPENED")
        original_func()
        print("ORDER COMPLETED")
    return wrapper


@restaurant_banner
def order():
    print("Preparing your pizza")


order()


#2
def ticket_decorator(func):
    def wrapper():
        print("Ticket Booking Started")
        func()
        print("Ticket Booking Successful")
    return wrapper


def book_ticket():
    print("Movie ticket booked for Avengers")


ticket = ticket_decorator(book_ticket)
ticket()

def ticket_decorator(func):
    def wrapper():
        print("Ticket Booking Started")
        func()
        print("Ticket Booking Successful")
    return wrapper


def book_ticket():
    print("Movie ticket booked for Avengers")


ticket = ticket_decorator(book_ticket)
ticket()

#3

def result_decorator(func):
    def wrapper():
        print("Checking Results")
        func()
        print("Result Published")
    return wrapper


def student_result():
    print("Student Marks: 85")


result = result_decorator(student_result)
result()