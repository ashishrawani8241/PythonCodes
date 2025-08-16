'''making a iot project logic for entry and exit'''

car = {
    # "car_A" : ('Dev_agni', '4300', '9 PM'),
    # "car_B" : ('Dev', '99003', '8 PM'),
    # "car_C" : ('agani', '34110', '6 PM')
} 
record = {}

def data_checker():
    car_X = input("\nEnter your Car : ")
    if car_X in car:
        print(car[car_X])
        Exit(car_X)
    else:
        print("entry Gate will be open")
        Entry(car_X)
    return car_X
    # return car[car_X]

def Entry(car_X): 
    global record
    key = car_X
    value = input("\nthe data of the car @ex:-('car_holder' , 'number' , 'time') : ")
    car[key] = value
    print(car)
    the_record = car.copy()
    record = the_record
    return record
    
def record_db(record):
    print(record)
    

def Exit(car_X):
    print("Exit gate will be open")
    car.pop(car_X)
    return car
 

def main():
# Entry()
# record_db(cars)
    while True:
        print("\n choose the following statement")
        print("1. Get to know that the car will be entering or exit")
        # print("2. To leave the parknig area")
        print("2. To see a car record")
        print("3. exit")
        choice = input("\nEnter Your choice : ")

        if (choice == '1'):
            data_checker()
        elif(choice == '2'):
            record_db(record)
        elif(choice == '3'):
            break
        else:
            print("Entere a valid! option")

            
if __name__ == '__main__':
    main()
