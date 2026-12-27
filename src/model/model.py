from sklearn import tree 

# tree1 - outfit tree2 - cap tree3 - boots


class OutfitClassifier:
    VERSION = '0.0.1'

    def __init__(self, max_depth=None, random_state=0):
        self.max_depth = max_depth
        self.random_state = random_state

        self.tree_1 = tree.DecisionTreeClassifier(
            max_depth=max_depth, 
            random_state=random_state
            )
        self.tree_2 = tree.DecisionTreeClassifier(
            max_depth=max_depth, 
            random_state=random_state
            )
        self.tree_3 = tree.DecisionTreeClassifier(
            max_depth=max_depth, 
            random_state=random_state
            )

    def predict(self, X):
        result_1 = self.tree_1.predict(X)
        result_2 = self.tree_2.predict(X)
        result_3 = self.tree_3.predict(X)

        return (
            int(result_1[0]), 
            int(result_2[0]), 
            int(result_3[0])
        )

    def fit(self, X, y_1, y_2, y_3):
        self.tree_1.fit(X, y_1)
        self.tree_2.fit(X, y_2)
        self.tree_3.fit(X, y_3)