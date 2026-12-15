class Function:
	def __init__(self, type_, arg, points, name):
		self.simulation = None
		self.type = type_
		self.arg = arg
		self.points = points
		self.name = name

	def __str__(self):
		return f"Function \"{self.name}\": RN{self.arg}, {self.type}{len(self.points)}"

	def __call__(self):
		if self.simulation is None:
			raise TypeError("Function is not bound to a Simulation")

		if self.type == "D":
			val = self.simulation.rngs[self.arg].random()
			for point in self.points:
				if point[0] >= val:
					break
			return point[1]
		elif self.type == "C":
			val = self.simulation.rngs[self.arg].random()
			if val <= self.points[0][0]:
				return self.points[0][1]
			for i in range(1, len(self.points)):
				x0, y0 = self.points[i - 1]
				x1, y1 = self.points[i]
				if val <= x1:
					if x1 == x0:
						return y1
					return y0 + (val - x0) * (y1 - y0) / (x1 - x0)
			return self.points[-1][1]
		else:
			raise NotImplementedError(f"Unsupported Function type \"{self.type}\"")
