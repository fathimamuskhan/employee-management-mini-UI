from employee import Employee
employee1=Employee(101,"john","john@example.com")
employee2=Employee(102,"peter","peter@example.com")
employee3=Employee(103,"liya","liya@example.com")
print(employee1.display_details())
print(employee2.display_details())
print(employee3.display_details())

from developer import Developer
developer = Developer(201, "peter", "peter@gmail.com", "python")
print(developer.display_details())

from manager import Manager
manager = Manager(202, "peter", "peter@gmail.com", "5")
print(manager.display_details())