import requests
import sys
limit =10
skip =0
all_products=[]

url= f'https://dummyjson.com/products?limit={limit}&skip={skip}'

response=requests.get(url,timeout=10)

response.raise_for_status()
data=response.json()

if 'products' not in data:
    print('Invalid API response: products key missing')
    sys.exit(1) 

if not isinstance(data['products'],list):
    print('products is not a list')
    sys.exit(1)

if len(data['products'])==0:
    print('products is empty')
    sys.exit(1)

total_products = data['total']
all_products.extend(data['products'])   
skip=limit+skip

while skip < total_products:
   url= f'https://dummyjson.com/products?limit={limit}&skip={skip}'

   response=requests.get(url,timeout=10)

   response.raise_for_status()

   data=response.json()

   if 'products' not in data:
        print('Invalid API response: products key missing')
        sys.exit(1) 

   if not isinstance(data['products'], list):
         print('products is not a list')
         sys.exit(1)

   if len(data['products'])==0:
        print('products is empty')
        sys.exit(1)

   all_products.extend(data['products'])
   skip=limit+skip

print("API total:", total_products)
print("Products collected:", len(all_products))

valid_products=[]
invalid_products=[]

for product in all_products:
    if'id'  in product:
        if isinstance(product['id'],int):
            if product['id']>0:

                if 'title' in product:
                    if isinstance(product['title'],str):
                        if product['title']!='':

                            if 'stock' in product:
                                if isinstance(product['stock'],int):
                                    if product['stock']>=0:
                                        valid_products.append({'id':product['id'],'title':product['title'],'stock':product['stock']})
                                    else:
                                        invalid_products.append({'product':product,
                                                                 'reason': 'stock is negative'})
                                else:
                                    invalid_products.append({'product':product,
                                                             'reason':'stock is not an integer'})    
                            else:
                                invalid_products.append({'product':product,
                                                         'reason':'stock is not in product'})
                        else:
                            invalid_products.append({'product':product,
                                                     'reason':'title is empty'})
                    else:
                        invalid_products.append({'product':product,
                                                 'reason':'title is not a string'})
                else:   
                    invalid_products.append({'product':product,
                                             'reason':'title is missing'})
            else:
                invalid_products.append({'product':product,
                                         'reason':'id must ne greater than zero'})
        else:
            invalid_products.append({'product':product,
                                     'reason':'id is not an integer'})
    else:
        invalid_products.append({'product':product,
                                'reason': "product id is missing"})

print('=========VALID PRODUCTS=========')
print('Valid products:', len(valid_products))

print('=========INVALID PRODUCTS=========')
print('Invalid products:', len(invalid_products))

low_stock_products=[]
for product in valid_products:
    if product['stock']<30:
        low_stock_products.append(product)

print('=========LOW STOCK PRODUCTS=========')
print('Low-stock count:', len(low_stock_products))

valid_id=[]

for product in valid_products:
    valid_id.append(product['id'])

unique_id=set(valid_id)
unique_count= len(unique_id)
total_id= len(valid_id)
duplicate_id= total_id-unique_count

missing_id=[]

for number in range (1, total_products+1):
    if number not in unique_id:
        missing_id.append(number)
print('Missing IDs:', missing_id)


if (
    total_id==total_products
    and unique_count== total_products
    and len(missing_id)==0
):
    print('final status: DATA COMPLETE')
else:
    print('final status:DATA NOT COMPLETE')



    




