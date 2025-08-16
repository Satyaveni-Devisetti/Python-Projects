import os
print('=================WELCOME TO SILENT AUCTION PROGRAM==================')
name=input('Enter your name?:')
bid=int(input('Enter your bid?:'))
data={
    'name':[],
    'bid':[]
}
def bid_data(name,bid):
    data['name'].append(name)
    data['bid'].append(bid)
    other=input('Do you want to continue:')
    while other=='yes' or other=='YES':
        os.system('cls')
        print('=================WELCOME TO SILENT AUCTION PROGRAM==================')
        name=input('Enter your name?:')
        bid=int(input('Enter your bid?:'))
        data['name'].append(name)
        data['bid'].append(bid)
        other=input('Do you want to continue:')
    if other=='no' or other=='NO':
        os.system('cls')
        max_bid=max(data['bid'])
        max_bid_index=data['bid'].index(max_bid)
        bid_name=data['name'][max_bid_index]
        print(f'The wineer is {bid_name} with the bid of ${max_bid}')
bid_data(name,bid)