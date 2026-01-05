from sympy import symbols, simplify, diff, solve, Rational

nrOfRows = 2
nrOfCols = 2
matrix = []

def printMatrix():
    for i in range(nrOfRows):
        print(matrix[i])

print('\nThe matrix NEEDS to be a 2x2, if not, reduce it before using this calculator')
print('Introduce ur values in a row-wise fashion')
for i in range(nrOfRows):
    row = []
    for j in range(nrOfCols):
        value = Rational(input(f'Q{i + 1}{j + 1}:')) # I use Rational here so to not get X = 0.272727272727273 instead of X = 3/11
        row.append(value)
    matrix.append(row)

# SADDLE POINT OR NO SADDLE POINT ?
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------
alphaMinVals = []
betaMaxVals = []

for j in range(nrOfCols):
    column = []
    for i in range(nrOfRows):
        column.append(matrix[i][j])
    betaMaxVals.append(max(column))
for row in matrix:
    alphaMinVals.append(min(row))

alpha = max(alphaMinVals)
beta = min(betaMaxVals)
saddlePointExist = False

if alpha == beta:
    saddlePointExist = True
#----------------------------------------------------------------------------------------------------------------------------------------------------------------------

print('\nThe matrix:')
printMatrix()
print('\nThe alpha and beta values:')
for i in range(nrOfRows):
    print(f'Alpha val. of row[{i + 1}] = {alphaMinVals[i]}')
for i in range(nrOfCols):
    print(f'Beta val. of col[{i + 1}] = {betaMaxVals[i]}')

print('\nWe compare the alpha and beta values....')
print('Is there or not a saddle point?')
if saddlePointExist:
    print(f'Saddle point exists: {alpha}, thats basically the answer to the exercise')
else:
    print('No saddle point, theres no equal alpha and beta values, its the hard way for u...')

M = 0
x, y = symbols('x y')
Y = 0
X = 0
derivMderivX = 0
derivMderivY = 0
if saddlePointExist == False:
    print('Ok, the first line X1 will be assigned the value "x", the second line will be assigned the value "1-x"')
    print('Ok, the first column Y1 will be assigned the value "y", the second column will be assigned the value "1-y"')
    print('\nThe matrix with the x, 1-x, y and 1-y next to their line/column')
    print("        y      1-y")
    print(f"x     {float(matrix[0][0]):>5.2f}   {float(matrix[0][1]):>5.2f}")
    print(f"1-x   {float(matrix[1][0]):>5.2f}   {float(matrix[1][1]):>5.2f}")

    print('\nNow u need to write the MAX alpha val. < v < MIN beta val.')
    print(f'For your example: alpha = {alpha} < v < {beta} = beta')
    print('\nNow write the following:')
    print(f'Case I: {matrix[0][0]} * x * y')
    print(f'Case II: {matrix[0][1]} * x * (1-y)')
    print(f'Case III: {matrix[1][0]} * (1-x) * y')
    print(f'Case IV: {matrix[1][1]} * (1-x) * (1-y)')
    
    expr = matrix[0][0]*x*y + matrix[0][1]*x*(1-y) + matrix[1][0]*(1-x)*y + matrix[1][1]*(1-x)*(1-y)
    M = simplify(expr)
    print(f'M = {M}')

    dx = diff(expr, x) # for ex: 11*Y - 7
    dy = diff(expr, y) # for ex: 11*X - 3
    x_sol = solve(dy, x)[0]
    y_sol = solve(dx, y)[0]
    Y = y_sol
    X = x_sol
    derivMderivX = dx
    derivMderivY = dy
    print(f'\n∂M / ∂X = {derivMderivX} => y = {Y}')
    print(f'∂M / ∂Y = {derivMderivY} => x = {X}')

    X1 = X
    X2 = 1 - X
    Y1 = Y
    Y2 = 1 - Y
    p1strats = [X1, X2]
    p2strats = [Y1, Y2]
    print(f'\nX1: x       x = {X1}')
    print(f'X2: 1-x     1-x = {X2} => X* = {p1strats} optimal strats for player one')
    print(f'Y1: y       y = {Y1}')
    print(f'Y2: 1-y     1-y = {Y2} => Y* = {p2strats} optimal strats for player two')

    v = M.subs({x: X, y: Y})
    v = simplify(v)
    v_decimal = round(float(v), 2)
    print(f'\nValue of the game, v = {v} = {v_decimal}')
    print(f'alpha = {alpha} < {v_decimal} = v < {beta} = beta')

    print(f'\nM(X*, Y1) = {matrix[0][0]} *  {X1} + {matrix[1][0]} * {X2} = {v}')
    print(f'M(X*, Y2) = {matrix[0][1]} *  {X1} + {matrix[1][1]} * {X2} = {v}')
    print(f'Player 1 has a minimal win of {v} or {v_decimal}, or interpret this as u want')
    print(f'\nM(X1, Y*) = {matrix[0][0]} *  {Y1} + {matrix[0][1]} * {Y2} = {v}')
    print(f'M(X2, Y*) = {matrix[1][0]} *  {Y1} + {matrix[1][1]} * {Y2} = {v}')
    print(f'Player 2 has a maximum loss of {v} or {v_decimal}, or interpret this as u want')

print('\n')
input('Press Enter to exit...')