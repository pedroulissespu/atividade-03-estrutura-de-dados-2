class RedBlackTreeMap:
    RED = True
    BLACK = False

    class _Node:
        __slots__ = ('key', 'value', 'parent', 'left', 'right', 'color')

        def __init__(self, key, value, parent=None, color=True):
            self.key = key
            self.value = value
            self.parent = parent
            self.left = None
            self.right = None
            self.color = color

    def __init__(self):
        self._root = None
        self._size = 0

    def size(self):
        return self._size

    def is_empty(self):
        return self._size == 0

    def _is_red(self, node):
        return node is not None and node.color == self.RED

    def _is_black(self, node):
        return node is None or node.color == self.BLACK

    def _set_color(self, node, color):
        if node is not None:
            node.color = color

    def _sibling(self, node):
        p = node.parent
        if p is None:
            return None
        return p.right if node == p.left else p.left

    def _rotate(self, child):
        p = child.parent
        g = p.parent

        if child == p.left:
            p.left = child.right
            if child.right:
                child.right.parent = p
            child.right = p
        else:
            p.right = child.left
            if child.left:
                child.left.parent = p
            child.left = p

        child.parent = g
        p.parent = child

        if g is None:
            self._root = child
        elif p == g.left:
            g.left = child
        else:
            g.right = child

    def _restructure(self, x):
        y = x.parent
        z = y.parent

        if (x == y.left) == (y == z.left):
            self._rotate(y)
            return y
        else:
            self._rotate(x)
            self._rotate(x)
            return x

    def _subtree_search(self, node, key):
        if node is None:
            return None
        if key == node.key:
            return node
        elif key < node.key:
            return self._subtree_search(node.left, key) if node.left else node
        else:
            return self._subtree_search(node.right, key) if node.right else node

    def _subtree_first(self, node):
        while node.left is not None:
            node = node.left
        return node

    def _subtree_last(self, node):
        while node.right is not None:
            node = node.right
        return node

    def _after(self, node):
        if node.right is not None:
            return self._subtree_first(node.right)
        walk = node
        above = walk.parent
        while above is not None and walk == above.right:
            walk = above
            above = above.parent
        return above

    def _before(self, node):
        if node.left is not None:
            return self._subtree_last(node.left)
        walk = node
        above = walk.parent
        while above is not None and walk == above.left:
            walk = above
            above = above.parent
        return above

    def set(self, key, value):
        if self._root is None:
            self._root = self._Node(key, value, color=self.BLACK)
            self._size = 1
            return

        node = self._subtree_search(self._root, key)

        if node.key == key:
            node.value = value
            return

        new_node = self._Node(key, value, parent=node)

        if key < node.key:
            node.left = new_node
        else:
            node.right = new_node

        self._size += 1
        self._fix_insert(new_node)

    def _fix_insert(self, x):
        if x == self._root:
            x.color = self.BLACK
            return

        parent = x.parent
        if self._is_black(parent):
            return 
        
        grandparent = parent.parent
        uncle = self._sibling(parent)

        if self._is_black(uncle):
            middle = self._restructure(x)
            middle.color = self.BLACK
            middle.left.color = self.RED
            middle.right.color = self.RED
        else:
            parent.color = self.BLACK
            uncle.color = self.BLACK
            grandparent.color = self.RED
            self._fix_insert(grandparent)

    def delete(self, key):
        if self._root is None:
            raise RuntimeError("Chave nao encontrada")

        node = self._subtree_search(self._root, key)

        if node.key != key:
            raise RuntimeError("Chave nao encontrada")

        if node.left is not None and node.right is not None:
            predecessor = self._subtree_last(node.left)
            node.key, node.value = predecessor.key, predecessor.value
            node = predecessor

        child = node.left if node.left is not None else node.right
        parent = node.parent

        if child is not None:
            child.parent = parent

        if parent is None:
            self._root = child
        elif node == parent.left:
            parent.left = child
        else:
            parent.right = child

        self._size -= 1

        if node.color == self.RED:
            pass 
        elif child is not None and child.color == self.RED:
            child.color = self.BLACK
        elif self._size > 0:
            self._fix_deficit(child, parent)

    def _fix_deficit(self, x, parent):
        if parent is None:
            return

        is_left = (x == parent.left)
        sibling = parent.right if is_left else parent.left

        if sibling is None:
            return

        if self._is_red(sibling):
            sibling.color = self.BLACK
            parent.color = self.RED
            self._rotate(sibling)
            sibling = parent.right if is_left else parent.left

        if sibling is None:
            return

        if self._is_black(sibling.left) and self._is_black(sibling.right):
            sibling.color = self.RED
            if self._is_red(parent):
                parent.color = self.BLACK
            else:
                self._fix_deficit(parent, parent.parent)
        else:
            if is_left:
                if self._is_black(sibling.right):
                    sibling.left.color = self.BLACK
                    sibling.color = self.RED
                    self._rotate(sibling.left)
                    sibling = parent.right
                sibling.color = parent.color
                parent.color = self.BLACK
                sibling.right.color = self.BLACK
                self._rotate(sibling)
            else:
                if self._is_black(sibling.left):
                    sibling.right.color = self.BLACK
                    sibling.color = self.RED
                    self._rotate(sibling.right)
                    sibling = parent.left
                sibling.color = parent.color
                parent.color = self.BLACK
                sibling.left.color = self.BLACK
                self._rotate(sibling)

    def get(self, key):
        if self.is_empty():
            raise RuntimeError("Chave nao encontrada")
        node = self._subtree_search(self._root, key)
        if node.key != key:
            raise RuntimeError("Chave nao encontrada")
        return node.value

    def find_min(self):
        if self.is_empty():
            raise RuntimeError("Mapa vazio")
        node = self._subtree_first(self._root)
        return (node.key, node.value)

    def find_ge(self, key):
        if self.is_empty():
            raise RuntimeError("Mapa vazio")
        node = self._subtree_search(self._root, key)
        if node.key < key:
            node = self._after(node)
        if node is None:
            raise RuntimeError("Nenhuma chave >= k")
        return (node.key, node.value)

    def find_range(self, start, stop):
        result = []
        if self.is_empty():
            return result
        node = self._subtree_search(self._root, start)
        if node.key < start:
            node = self._after(node)
        while node is not None and node.key < stop:
            result.append((node.key, node.value))
            node = self._after(node)
        return result

    def _inorder_keys(self, node, keys):
        if node is None:
            return
        self._inorder_keys(node.left, keys)
        keys.append(node.key)
        self._inorder_keys(node.right, keys)

    def print_inorder(self):
        keys = []
        self._inorder_keys(self._root, keys)
        print(' '.join(str(k) for k in keys))

    def _print_subtree(self, node, prefix, is_right):
        if node is None:
            return
        color = 'R' if node.color else 'B'
        connector = '\u251c\u2500\u2500 ' if is_right else '\u2514\u2500\u2500 '
        print(f"{prefix}{connector}{node.key} ({color})")
        child_prefix = prefix + ('\u2502   ' if is_right else '    ')
        self._print_subtree(node.right, child_prefix, True)
        self._print_subtree(node.left, child_prefix, False)

    def print_tree(self):
        if self._root is None:
            print("(arvore vazia)")
            return
        color = 'R' if self._root.color else 'B'
        print(f"\u2514\u2500\u2500 {self._root.key} ({color})")
        self._print_subtree(self._root.right, '    ', True)
        self._print_subtree(self._root.left, '    ', False)

    def _height(self, node):
        if node is None:
            return 0
        return 1 + max(self._height(node.left), self._height(node.right))

    def height(self):
        return self._height(self._root)

    def _black_height(self, node):
        if node is None:
            return 0
        bh = self._black_height(node.left)
        return bh + (1 if self._is_black(node) else 0)

    def black_height(self):
        return self._black_height(self._root)


def main():
    print("=" * 42)
    print("EXERCICIO 1: RedBlackTreeMap")
    print("=" * 42)

    rbt = RedBlackTreeMap()

    print("\nConstruindo Arvore Rubro-Negra:")
    for k in [44, 17, 78, 32, 50, 88, 48, 62]:
        rbt.set(k, k * 10)

    print("Inorder:", end=" ")
    rbt.print_inorder()
    print("Arvore:")
    rbt.print_tree()

    print("\nInserindo chave 54 (demonstra rebalanceamento)...")
    rbt.set(54, 540)
    print("Inorder:", end=" ")
    rbt.print_inorder()
    print("Arvore apos insercao:")
    rbt.print_tree()

    print("\nDeletando chave 32 (demonstra rebalanceamento)...")
    rbt.delete(32)
    print("Inorder:", end=" ")
    rbt.print_inorder()
    print("Arvore apos remocao:")
    rbt.print_tree()

    print("\nOperacoes do mapa:")
    print(f"get(50) = {rbt.get(50)}")

    min_p = rbt.find_min()
    print(f"findMin() = ({min_p[0]}, {min_p[1]})")

    ge_p = rbt.find_ge(55)
    print(f"findGe(55) = ({ge_p[0]}, {ge_p[1]})")

    range_p = rbt.find_range(40, 70)
    print("findRange(40, 70):", " ".join(f"({k},{v})" for k, v in range_p))

    print("\nDeletando chave 88...")
    rbt.delete(88)
    print("Inorder:", end=" ")
    rbt.print_inorder()
    print("Arvore apos remocao:")
    rbt.print_tree()

    insercoes = [18, 90, 27, 67, 52, 11, 31, 41, 81, 44,
                 49, 14, 21, 91, 33, 12, 16, 74, 76, 17, 8, 64]

    print("\n" + "=" * 42)
    print("EXERCICIO 2: Insercoes na Rubro-Negra")
    print(f"({','.join(str(x) for x in insercoes)})")
    print("=" * 42)

    rbt2 = RedBlackTreeMap()
    for k in insercoes:
        rbt2.set(k, k * 10)
        print(f"\nApos inserir {k}:")
        print("Inorder:", end=" ")
        rbt2.print_inorder()
        rbt2.print_tree()

    print(f"\nNumero de chaves: {rbt2.size()}")
    print(f"Altura da arvore: {rbt2.height()}")
    print(f"Altura negra: {rbt2.black_height()}")

    remocoes = [49, 18, 27, 31, 21, 90, 76, 11, 8, 14,
                33, 16, 74, 81, 91, 41, 17, 52, 44, 12, 64, 67]

    print("\n" + "=" * 42)
    print("EXERCICIO 3: Remocoes na Rubro-Negra")
    print(f"({','.join(str(x) for x in remocoes)})")
    print("=" * 42)

    for k in remocoes:
        rbt2.delete(k)
        print(f"\nApos remover {k}:")
        print("Inorder:", end=" ")
        rbt2.print_inorder()
        rbt2.print_tree()


if __name__ == '__main__':
    main()
