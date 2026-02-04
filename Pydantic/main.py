from pydantic import BaseModel , Field

# class User(BaseModel):
#     id : int
#     name : str
#     age : int

# def greet():  
#     # user = User(id = 1,name = 'dh', age = 22)
    
#     '''model to dictionary'''
#     # a=user.model_dump()
#     # print(a)
    
#     '''model to json'''
#     # b=user.model_dump_json()
#     # print(b)
    
#     '''Different ways to create a dictionary'''
#     # data = {'id' : 1, 'name' : 'dhiraj' , 'age' : 22}
    
#     # user = User(**data)
#     # print(user)
    
#     # user = User.model_validate(data)
#     # print(user)
    
# greet()

class User(BaseModel):
    name : str = Field(min_length=1,max_length=4)
    age : int = Field(gt=0 , lt=18)
    email : str
    
def greet():
    user = User(name='dh',age=12,email='dhi@gmail.com')
        
    print(user.model_dump())
        
greet()