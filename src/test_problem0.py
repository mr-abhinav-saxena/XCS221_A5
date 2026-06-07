import util, submission

search = submission.BacktrackingSearch()
search.solve(submission.create_chain_csp(3))
# As manually calculated in question 0.b (iii),
# this program verified that it made 7 backtrack() calls