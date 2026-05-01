import numpy as np

oneDArray = [1,2,3,4]
twoDArray1 = np.array([[100.00, 101.5, 99.5, 101.0],
                       [101.0, 102.0, 100.5, 101.9],
                       [101.8, 103.0, 101.0, 102.5]])

twoDArray2 = np.array([[200.00, 201.5, 299.5, 201.0],
                       [201.0, 202.0, 200.5, 201.8],
                       [201.8, 203.0, 201.0, 202.5]])

# max()
print('Max values from twoDArray1', np.max(twoDArray1))

# min()
print('Min values from twoDArray1', np.min(twoDArray1))

# sum()
print('Sum values from twoDArray1', np.sum(twoDArray1))

# prod()
print('Prod values from twoDArray1', np.prod(twoDArray1))

# Scalar Operation
print('Scalar Operation twoDArray1 : ', twoDArray1 * 2)

# relationla operation
print('relational Operation twoDArray1 : ', twoDArray1 == 100.0)

# vector operation
print('Vector Operation of twoDArray1*twoDArray2 : ', twoDArray1*twoDArray2)

# mean
print('Mean : ', np.mean(twoDArray1))
# median
print('Median : ', np.median(twoDArray1))
# standardization
print('STD : ', np.std(twoDArray1))
# variance
print('Variance : ', np.var(twoDArray1))

# Indexing
print('Indexing 1 d array : ', oneDArray[0:4])
print('Indexing 2 D Array : ', twoDArray1[1:, 1:3])

# Iteration
for i in oneDArray:
    print('Iteration of 1 D Array : ', i)

for i in twoDArray1:
    print('Iteration of 2 D Array : ', i)