import json

def build_matrix(data):
    """
    Build 2d array indicating wins for row and losses for column.
    
    Args:
        data: File in json format representing wins/losses for each team.
    """
    # Sort team names for consistency
    teams = data.keys()
    sorted_teams = sorted(teams)
    res = []
    
    # Add header row
    names_header = ['Tm'] + sorted_teams
    res.append(names_header)
    
    # Build matrix
    for row in sorted_teams:
        curr_row = [row]
        for col in sorted_teams:
            if col == row:
                curr_row.append('--')
            else:
                num_wins = data[row][col]['W']
                curr_row.append(str(num_wins))
        res.append(curr_row)
        
    res.append(names_header)       
    return res

def print_matrix(matrix):
    """
    Print the formatted matrix table.
    
    Args:
        matrix: List of lists representing the table.
    """
    flattened_list = [item for row in matrix for item in row]
    col_width = len(max(flattened_list,key=len))+1
    separator = ('|' + '-'*(col_width+1))*len(matrix[0]) + '|'
    
    for row_idx, row in enumerate(matrix):
        # Print separator each iteration
        print(separator)
        
        # Handle row formatting
        row_cells = []
        for cell in row:
            row_cells.append(f"{cell:>{col_width}} ")
        print('|' + '|'.join(row_cells) + '|')
    print(separator)
    
if __name__ == "__main__":
    with open('ex.json','r') as f:
        data = json.load(f)
    matrix = build_matrix(data)
    print_matrix(matrix)
    
    
