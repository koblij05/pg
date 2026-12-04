from abc import ABC, abstractmethod

class Piece(ABC):
    def __init__(self, color, position):
        """
        Inicializuje šachovou figurku.
        
        :param color: Barva figurky ('white' nebo 'black').
        :param position: Aktuální pozice na šachovnici jako tuple (row, col).
        """
        self.__color = color
        self.__position = position

    @abstractmethod
    def possible_moves(self):
        """
        Vrací všechny možné pohyby figurky.
        Musí být implementováno v podtřídách.
        
        :return: Seznam možných pozic [(row, col), ...].
        """
        pass

    @staticmethod
    def is_position_on_board(position):
        return 1 <= position[0] <= 8 and 1 <= position[1] <= 8

    @staticmethod
    def filter_positions_on_board(positions):
        results = []
        for position in positions:
            if Piece.is_position_on_board(position):
                results.append(position)
        return results

    @property
    def color(self):
        return self.__color

    @property
    def position(self):
        return self.__position

    @position.setter
    def position(self, new_postion):
        self.__position = new_postion

    def to_str(self, name = "Piece"):
        return f'{name}({self.color}) at position {self.position}'

    def __str__(self):
        return self.to_str()

class Pawn(Piece):
    def possible_moves(self):
        row, col = self.position
        moves = []
        if self.color == "black":
            moves.append((row - 1, col))
            if row == 7:
                moves.append((row - 2, col))
        else:
            moves.append((row + 1, col))
            if row == 2:
                moves.append((row + 2, col))
        return self.filter_positions_on_board(moves)
    
    def __str__(self):
        return self.to_str('Pawn')

class Knight(Piece):
    def possible_moves(self):
        row, col = self.position
        moves = [
            (row + 2, col + 1), (row + 2, col - 1),
            (row - 2, col + 1), (row - 2, col - 1),
            (row + 1, col + 2), (row + 1, col - 2),
            (row - 1, col + 2), (row - 1, col - 2)
        ]
        return self.filter_positions_on_board(moves)
    
    def __str__(self):
        return self.to_str('Knight')

class Bishop(Piece):
    def possible_moves(self):
        row, col = self.position
        moves = []
        for step in range(1,8):
            moves.append((row + step, col + step))
            moves.append((row + step, col - step))
            moves.append((row - step, col + step))
            moves.append((row - step, col - step))
        return self.filter_positions_on_board(moves)

    def __str__(self):
        return self.to_str('Bishop')

class Rook(Piece):
    def possible_moves(self):
        row, col = self.position
        moves = []
        for step in range(1,8):
            moves.append((row, col + step))
            moves.append((row, col - step))
            moves.append((row + step, col))
            moves.append((row - step, col))
        return self.filter_positions_on_board(moves)
    
    def __str__(self):
        return self.to_str('Rook')

class Queen(Piece):
    def possible_moves(self):
        row, col = self.position
        moves = []
        for step in range(1,8):
            moves.append((row + step, col + step))
            moves.append((row + step, col - step))
            moves.append((row - step, col + step))
            moves.append((row - step, col - step))
            moves.append((row, col + step))
            moves.append((row, col - step))
            moves.append((row + step, col))
            moves.append((row - step, col))
        return self.filter_positions_on_board(moves)
    
    def __str__(self):
        return self.to_str('Queen')

class King(Piece):
    def possible_moves(self):
        row, col = self.position
        moves = []
        moves.append((row + 1, col + 1))
        moves.append((row + 1, col - 1))
        moves.append((row - 1, col + 1))
        moves.append((row - 1, col - 1))
        moves.append((row, col + 1))
        moves.append((row, col - 1))
        moves.append((row + 1, col))
        moves.append((row - 1, col))
        return self.filter_positions_on_board(moves)
    
    def __str__(self):
        return self.to_str('King')

if __name__ == "__main__":
    piece = Pawn("black", (1, 2))
    print(piece)
    print(piece.possible_moves())

    piece = Knight("black", (1, 2))
    print(piece)
    print(piece.possible_moves())

    piece = Bishop("black", (1, 2))
    print(piece)
    print(piece.possible_moves())
    
    piece = Rook("black", (1, 2))
    print(piece)
    print(piece.possible_moves())

    piece = Queen("black", (1, 2))
    print(piece)
    print(piece.possible_moves())

    piece = King("black", (1, 2))
    print(piece)
    print(piece.possible_moves())