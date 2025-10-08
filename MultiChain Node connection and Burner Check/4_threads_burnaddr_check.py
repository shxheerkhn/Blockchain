
target_burn_addr = '1XXXXXXXd4XXXXXXtXXXXXXXYPXXXXXXULy9ef'
thread_inputs = list()

for i in range(4):
    inp = input(f'Node {i+1} Enter burn address: ')
    thread_inputs.append(inp)

correct_lst=list()
incorr=[]


print('CHECKING FOR VALID BURN ADDRESSES')


correct_lst = [thread_inputs.index(i) for i in thread_inputs if i==target_burn_addr]
incorr = [thread_inputs.index(i) for i in thread_inputs if i!=target_burn_addr]

[print(f'Node {i+1} submitted the correct burn address (VALIDATED)') for i in correct_lst]
[print(f'Node {i+1} entered the wrong burn address') for i in incorr] 




if __name__ == "__main__":
    pass 




