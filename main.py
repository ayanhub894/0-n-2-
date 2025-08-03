def o_n_power(num): 
    for i in range(num): 
        for j in range(num): 
            print("*", end=" ")  
        print()

    print(f"The number of iterations for {num} is {num * num}") 
o_n_power(7) 
o_n_power(3)
print(f"The nunber of iterations is n^2")