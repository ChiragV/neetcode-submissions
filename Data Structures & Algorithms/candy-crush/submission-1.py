class Solution:
    def candyCrush(self, board: List[List[int]]) -> List[List[int]]:
        m,n=len(board),len(board[0])

        '''
        so we start from bottom one, if it is zero, we continue
        if not then we compare current 
        '''
        def find():
            crushed_set=set()
            # Check vertically adjacent candies
            for r in range(1,m-1): #because we will do r-1 that is why starting with 1
                for c in range(n):
                    if board[r][c]==0:
                        continue
                    if board[r][c]==board[r-1][c]==board[r+1][c]:
                        crushed_set.add((r,c))
                        crushed_set.add((r+1,c))
                        crushed_set.add((r-1,c))
            #because we will do r-1 that is why starting with 1
            for r in range(m): 
                for c in range(1,n-1):
                    if board[r][c]==0:
                        continue
                    if board[r][c]==board[r][c-1]==board[r][c+1]:
                        crushed_set.add((r,c))
                        crushed_set.add((r,c-1))
                        crushed_set.add((r,c+1))
            return crushed_set
        
        def crush(crushed_set):
            for (r,c) in crushed_set:
                board[r][c]=0
            
        def drop():
            """
            Make candies fall down (gravity) after crushed cells were set to 0.

            Picture each column on its own. Row index 0 is the TOP of the board,
            and row index m - 1 is the BOTTOM. Candies fall toward the BOTTOM,
            which means toward the LARGER row index.

            Goal for every column: push all non-zero candies to the bottom while
            keeping their original order, so all the 0s (empty cells) end up on top.

            Example column (written top to bottom, index on the left):

                row 0:  1                     row 0:  0
                row 1:  2                     row 1:  0
                row 2:  0      --drop()-->    row 2:  1
                row 3:  3                     row 3:  2
                row 4:  0                     row 4:  3
            """

            # ---------------------------------------------------------------
            # Outer loop: handle ONE column at a time.
            # range(n) gives c = 0, 1, 2, ..., n - 1 (left to right).
            # Columns don't affect each other: a candy only falls straight down
            # inside its own column.
            # ---------------------------------------------------------------
            for c in range(n):

                # -----------------------------------------------------------
                # lowest_zero = the row index of the LOWEST empty cell (0)
                # that still needs to be filled by a falling candy.
                #
                # Why start at -1?
                #   -1 here is NOT a row. It is a "nothing found yet" marker.
                #   Real rows are numbered 0 to m - 1, so -1 can never be
                #   confused with a real position on the board.
                #   While lowest_zero is -1, we have not seen any empty cell
                #   below the current row, so no candy needs to move yet.
                #
                # It is reset to -1 for every new column because each column
                # is processed independently.
                # -----------------------------------------------------------
                lowest_zero = -1

                # -----------------------------------------------------------
                # Inner loop: walk the rows from the BOTTOM up to the TOP.
                #
                # range(start, stop, step):
                #   start = m - 1  -> begin at the last row (the bottom).
                #                     If m = 5, rows are 0..4, so start = 4.
                #   stop  = -1     -> Python stops BEFORE the stop value and
                #                     never includes it. So the last r we get
                #                     is 0 (the top row).
                #                     If we wrote stop = 0 instead, row 0 would
                #                     be skipped. That is why it must be -1.
                #   step  = -1     -> count DOWNWARD by 1 each time
                #                     (moving UP the board).
                #
                # With m = 5 this gives: r = 4, 3, 2, 1, 0
                # (Same as writing: for r in reversed(range(m)))
                #
                # Why bottom to top?
                #   Candies fall down, so the bottom must be settled first.
                #   Scanning upward, we always discover the empty cells BELOW
                #   a candy before we reach that candy.
                # -----------------------------------------------------------
                for r in range(m - 1, -1, -1):

                    # -------------------------------------------------------
                    # CASE 1: the current cell is empty (0).
                    #
                    # Remember it as a slot a candy can fall into.
                    #
                    # Why max(lowest_zero, r)?
                    #   - If this is the FIRST empty cell we have seen,
                    #     lowest_zero is still -1, and max(-1, r) = r.
                    #     So lowest_zero becomes this row.
                    #   - If we ALREADY have an empty slot lower down,
                    #     that slot has a bigger index than r (it is further
                    #     down), so max keeps the old, lower slot.
                    #     Example: max(3, 2) = 3. We must fill row 3 before
                    #     row 2, because the bottom fills first.
                    # -------------------------------------------------------
                    if board[r][c] == 0:
                        lowest_zero = max(lowest_zero, r)

                    # -------------------------------------------------------
                    # CASE 2: the current cell is a candy (non-zero) AND
                    #         there is an empty slot below it.
                    #
                    # "lowest_zero >= 0" means "we have found a real empty
                    # row below". If it were still -1, there would be nothing
                    # empty underneath and the candy should stay put.
                    # -------------------------------------------------------
                    elif lowest_zero >= 0:

                        # Move the candy down into the lowest empty slot.
                        # Python's tuple swap exchanges the two values in one
                        # line, with no temporary variable needed:
                        #   - board[lowest_zero][c] gets the candy
                        #   - board[r][c] gets the 0 (this cell is now empty)
                        board[r][c], board[lowest_zero][c] = board[lowest_zero][c], board[r][c]

                        # ---------------------------------------------------
                        # The slot at lowest_zero is now FILLED, so the next
                        # empty slot is the cell directly ABOVE it, which is
                        # index lowest_zero - 1 (smaller index = higher up).
                        #
                        # Why is that cell guaranteed to be empty (0)?
                        #   Every cell between lowest_zero and r was either
                        #   already 0, or its candy was moved down earlier.
                        #   And row r itself just became 0 from the swap.
                        #   So the empty cells always form one solid block
                        #   sitting right on top of the settled candies.
                        # ---------------------------------------------------
                        lowest_zero -= 1

                    # -------------------------------------------------------
                    # CASE 3 (no code needed): the cell is a candy, but
                    # lowest_zero is still -1.
                    #
                    # Nothing below it is empty. It is resting on the bottom
                    # or on other candies, so it stays exactly where it is.
                    # -------------------------------------------------------


        # -------------------------------------------------------------------
        # Full trace for one column: [1, 2, 0, 3, 0] (top to bottom), m = 5
        #
        #   r   board[r]   action                          column after     lowest_zero
        #   -   --------   ------------------------------  ---------------  -----------
        #   -      -       start                           [1,2,0,3,0]          -1
        #   4      0       first empty: max(-1,4)=4        [1,2,0,3,0]           4
        #   3      3       candy, slot below: swap 3<->4   [1,2,0,0,3]           3
        #   2      0       empty: max(3,2)=3, no change    [1,2,0,0,3]           3
        #   1      2       candy, slot below: swap 1<->3   [1,0,0,2,3]           2
        #   0      1       candy, slot below: swap 0<->2   [0,0,1,2,3]           1
        #
        # Result: [0, 0, 1, 2, 3] -> candies at the bottom, same order, zeros on top.
        # -------------------------------------------------------------------

        crushed_set = find()
        while crushed_set:
            crush(crushed_set)
            drop()
            crushed_set = find()

        return board