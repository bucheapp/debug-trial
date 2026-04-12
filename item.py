import breaking_blocks

class Item:
	def __init__(self, x, y, width, height):
		self.x = x
		self.y = y
		self.width = width
		self.height = height

	def draw(self, screen):
		raise NotImplementedError

	def apply_effect(self,paddle_width):
		raise NotImplementedError

class PaddleShrinkItem(Item):
	def draw(self,pygame,screen):
		pygame.draw.rect(screen, (0, 0, 255), (self.x, self.y, self.width, self.height))
		self.y += 0.2
	def apply_effect(self, paddle_width):
		if(breaking_blocks.previous_paddle_width == paddle_width):
			paddle_width *= 0.5
		return paddle_width

class PaddleExpandItem(Item):
	def draw(self,pygame,screen):
		pygame.draw.rect(screen, (0, 255, 0), (self.x, self.y, self.width, self.height))
		self.y += 0.2
	def apply_effect(self, paddle_width):
		if(breaking_blocks.previous_paddle_width == paddle_width):
			paddle_width *= 1.5
		return paddle_width

items = []

def appearPaddleShrinkItem(x,y,width,height):
	item = PaddleShrinkItem(x,y,width,height)
	items.append(item)

def appearPaddleExpandItem(x,y,width,height):
	item = PaddleExpandItem(x,y,width,height)
	items.append(item)

def checkItemsCollision(screen_height,paddle_x, paddle_y, paddle_width, paddle_height):
	for item in items[:]:
		if (
			paddle_x < item.x + item.width and
			paddle_x + paddle_width > item.x and
			paddle_y < item.y + item.height and
			paddle_y + paddle_height > item.y
		):
			items.remove(item)
			return item.apply_effect(paddle_width)
		if(item.y > screen_height):
			items.remove(item)
	return 0
	

def drawItems(pygame,screen):
	for item in items:
		item.draw(pygame,screen)