from tkinter import *
import pickle
from random import randrange

class Options(Frame):
	def __init__(self, boss):
		Frame.__init__(self, bg="white")
		
		self.deplVar, self.growVar = IntVar(), IntVar()
		self.deplVar.set(boss.depl)
		self.growVar.set(boss.grow)
		
		self.niveau = IntVar()
		self.niveau.set(boss.niv)
		
		self.gameoverVar = StringVar()
		self.gameoverVar.set(boss.g_over)
		
		self.minVar, self.numVar = IntVar(), IntVar()
		self.minVar.set(boss.min)
		self.numVar.set(boss.num)
		
		self.fenScores, self.fenConfig, self.fenHelp, self.fenInstructions = None, None, None, None
		
		self.opt1 = Menubutton(self, text="Jeu", bg="white")
		self.opt1.pack(side=LEFT)
		
		menu = Menu(self.opt1, tearoff=0)
		menu.add_command(label="Nouvelle partie", command=self.newPart)
		
		cas = Menu(menu, tearoff=0)
		cas.add_radiobutton(label="Facile", value=0, variable=self.niveau, command=self.defineLevel)
		cas.add_radiobutton(label="Moyen", value=1, variable=self.niveau, command=self.defineLevel)
		cas.add_radiobutton(label="Difficile", value=2, variable=self.niveau, command=self.defineLevel)
		
		menu.add_cascade(label="Niveau", menu=cas)
		menu.add_command(label="Scores", command=self.viewScores)
		menu.add_command(label="Configuration", command=self.config)
		menu.add_separator()
		menu.add_command(label="Instructions", command=self.instructions)
		
		self.opt1.config(menu=menu)
		
		opt2 = Menubutton(self, text="A propos", bg="white")
		opt2.pack(side=LEFT)
		menu = Menu(opt2, tearoff=0)
		menu.add_command(label="Aide", command=self.help)
		
		opt2.configure(menu=menu)
		
	def viewScores(self):
		self.master.field.ps = True
		
		if self.fenScores:
			self.fenScores.destroy()
				
		self.view_score = self.master.field.data["level"]
		txt = " > Les derniers scores"
		self.txtLevel = ["Facile", "Moyen", "Difficile"]
		root = Toplevel(self)
		self.fenScores = root
		root.title("Snakes | Scores")
		root.resizable(width=False, height=False)
		
		snakes = self.master.field.data["score"]
		snake_1 = snakes["snake_1"]
		snake_2 = snakes["snake_2"]
		ij = self.view_score
		
		self.titleLabel = Label(root, text=self.txtLevel[ij]+txt, anchor=W)
		self.titleLabel.pack(fill=X, padx=10, pady=10)
		
		self.txtRemoved = self.txtLevel.pop(self.view_score)
		
		f0 = Frame(root)
		Label(f0, text="Toi ").pack(side=LEFT)
		Label(f0, text="Red-snake").pack(side=LEFT, padx=10)
		Label(f0, text="Appréciation").pack()
		f0.pack(fill=X, padx=10, pady=10)
		
		ii = 0
		self.snakes_label, self.snakes_app = [0]*10, [0]*5
		for xy in range(0, len(snake_1[ij])):
			fra = Frame(root)
			if snake_1[ij][xy] > -1 and snake_2[ij][xy] > -1:
				self.snakes_label[2*ii] = Label(fra, text=self.master.field.convertisseur(snake_1[ij][xy], None))	
				self.snakes_label[2*ii+1] = Label(fra, text=self.master.field.convertisseur(snake_2[ij][xy], None))
				txt_app, cc = "Nul", "grey"
				if snake_2[ij][xy] > snake_1[ij][xy]:
					txt_app, cc = "Perdu", "red"
				elif snake_1[ij][xy] > snake_2[ij][xy]:
					txt_app, cc = "Gagné", "green"
				self.snakes_app[ii] = Label(fra, text=txt_app, fg=cc)
				
				self.snakes_label[2*ii].pack(side=LEFT)
				self.snakes_label[2*ii+1].pack(side=LEFT, padx=10)
				self.snakes_app[ii].pack()
			else:
				self.snakes_label[2*ii] = Label(fra, text="   -   ")	
				self.snakes_label[2*ii+1] = Label(fra, text="   -   ")
				self.snakes_app[ii] = Label(fra, text="")
				
				self.snakes_label[2*ii].pack(side=LEFT)
				self.snakes_label[2*ii+1].pack(side=LEFT, padx=10)
				self.snakes_app[ii].pack()
			fra.pack(fill=X, padx=10, pady=10)
			ii += 1
		
		self.rbtn = Button(root, text="Mettre à zéro", bg="orange", state=[NORMAL, DISABLED][0 > snake_1[ij][0]], command=self.putAtzero)
		self.rbtn.pack(side=LEFT, padx=5, pady=5)
		fr = Frame(root, bd=.5, relief=SOLID)
		Label(fr, text="Voir les scores du niveau").pack(padx=1, pady=5)
		self.b1 = Button(fr, text=self.txtLevel[1], bg="light blue", command=self.viewScore_one)
		self.b1.pack(side=RIGHT, padx=5, pady=5)
		self.b0 = Button(fr, text=self.txtLevel[0], bg="light blue", command=self.viewScore_zero)
		self.b0.pack(side=RIGHT, padx=5, pady=5)
		fr.pack(side=RIGHT, padx=5, pady=5)
		root.mainloop()
		
	def viewScore_zero(self):
		txt = " > Les derniers scores"
		r = self.txtLevel.pop(0)
		self.titleLabel.config(text=r+txt)
		self.b0.config(text=self.txtRemoved)	
		self.txtLevel.insert(0, self.txtRemoved)
		self.txtRemoved = r
		if r.lower() == "facile":
			self.view_score = 0
		elif r.lower() == "moyen":
			self.view_score = 1
		else:
			self.view_score = 2
		self.viewScore()
		
	def viewScore_one(self):
		txt = " > Les derniers scores"
		r = self.txtLevel.pop(1)
		
		self.titleLabel.config(text=r+txt)
		self.b1.config(text=self.txtRemoved)
		self.txtLevel.append(self.txtRemoved)
		self.txtRemoved = r
		if r.lower() == "facile":
			self.view_score = 0
		elif r.lower() == "moyen":
			self.view_score = 1
		else:
			self.view_score = 2
		self.viewScore()
		
	def viewScore(self):
		ij = self.view_score
		snakes = self.master.field.data["score"]
		snake_1 = snakes["snake_1"][ij]
		snake_2 = snakes["snake_2"][ij]
		
		if 0 > snake_1[0]:
			self.rbtn.config(state=DISABLED)
		else:
			self.rbtn.config(state=NORMAL)
			
		for ii in range(0, 5):
			if snake_1[ii] > -1 and snake_2[ii] > -1:
				self.snakes_label[2*ii].config(text=self.master.field.convertisseur(snake_1[ii], None))
				self.snakes_label[2*ii+1].config(text=self.master.field.convertisseur(snake_2[ii], None))
				
				txt_app, cc = "Nul", "grey"
				if snake_2[ii] > snake_1[ii]:
					txt_app, cc = "Perdu", "red"
				elif snake_1[ii] > snake_2[ii]:
					txt_app, cc = "Gagné", "green"
				self.snakes_app[ii].config(text=txt_app, fg=cc)
			else:
				self.snakes_label[2*ii].config(text="   -   ")
				self.snakes_label[2*ii+1].config(text="    -    ")
				self.snakes_app[ii].config(text="")

	def putAtzero(self):
		snakes = self.master.field.data["score"]
		snakes["snake_1"][self.view_score] = [-1, -1, -1, -1, -1]
		snakes["snake_2"][self.view_score] = [-1, -1, -1, -1, -1]
		self.viewScore()
		self.master.field.saveData()
		
	def defineLevel(self):
		niv = ["Facile", "Moyen", "Difficile"]
		e = self.niveau.get()
		if e != self.master.field.data["level"]:
			self.master.niv = e
			if self.master.field.isPlaying:
				self.newPart()
			self.master.field.data["level"] = e
			self.master.field.level = e
			self.master.niveauscore.niveauLabel.config(text="Niveau > {}".format(niv[e]))
			self.master.field.saveData()
		
	def newPart(self):
		self.master.field.pause()
		self.master.field.can.delete(ALL)
		self.master.field.initialization()
		self.master.niveauscore.scoreLabel.config(text="Score > 0000")
		self.master.field.start()
		self.master.niveauscore.redsnakescoreLabel.config(text="0000")
		
	def config(self):
		if self.fenConfig and self.fenConfig.winfo_exists():
			self.fenConfig.destroy()
		else:
			self.deplVar.set(self.master.depl)
			self.growVar.set(self.master.grow)
			self.gameoverVar.set(self.master.g_over)
			self.minVar.set(self.master.min)
			self.numVar.set(self.master.num)
			
		self.master.field.ps = True
		fen = Toplevel(self)
		self.fenConfig = fen
		fen.title("Snakes | Configuration")
		fen.resizable(width=False, height=False)
	
		fra1 = Frame(fen, bd=.5, relief=SOLID)
		fra1.pack(fill=X, ipadx=5, ipady=5, padx=5, pady=5)
	
		Label(fra1, bd=1, anchor=W, justify=LEFT, text="> Déplacement automatique").pack(fill=X)
		Radiobutton(fra1, text="Non", value=0, variable=self.deplVar).pack(side=LEFT)
		Radiobutton(fra1, text="Oui", value=1, variable=self.deplVar).pack(side=LEFT)
		
		fra2 = Frame(fen, bd=.5, relief=SOLID)
		fra2.pack(fill=X, ipadx=5, ipady=5, padx=5, pady=5)
	
		Label(fra2, bd=1, anchor=W, justify=LEFT, text="> Allonger les serpents").pack(fill=X)
		Radiobutton(fra2, text="Non", value=0, variable=self.growVar).pack(side=LEFT)
		Radiobutton(fra2, text="Oui", value=1, variable=self.growVar).pack(side=LEFT)
		
		fra3 = Frame(fen, bd=.5, relief=SOLID)
		fra3.pack(fill=X, ipadx=5, ipady=5, padx=5, pady=5)
		
		Label(fra3, text="> La partie se termine : ", anchor=W).pack(fill=X)
		Radiobutton(fra3, text="Si je cogne le mur", state=DISABLED, anchor=W).pack(fill=X)
		self.minRbutton = Radiobutton(fra3, text="A la fin du minuteur ({} min)".format(self.minVar.get()), value="min", anchor=W, variable=self.gameoverVar, command=self.defineGover)
		self.minRbutton.pack(fill=X)
		self.minScale = Scale(fra3, from_=1, to=5, showvalue=0, orient=HORIZONTAL, tickinterval=1, variable=self.minVar, command=self.updateTextMin)
		self.minScale.pack()
		
		self.numRbutton = Radiobutton(fra3, text="Avec un score maxi de {}".format(self.numVar.get()), anchor=W, value="num", variable=self.gameoverVar, command=self.defineGover)
		self.numRbutton.pack(fill=X)
		self.numScale = Scale(fra3, from_=100, to=500, length=200,orient=HORIZONTAL, tickinterval=100, variable=self.numVar, command=self.updateTextNum)
		self.numScale.pack()
		
		okButton = Button(fen, text="Ok", bg="light blue", command=self.valid)
		okButton.pack(side=RIGHT, ipadx=5, ipady=5, padx=5, pady=5)
		
		self.defineGover()
		fen.mainloop()
		
	def updateTextNum(self, e):
		self.numRbutton.config(text="Avec un score maxi de {}".format(e))
		
	def updateTextMin(self, e):
		self.minRbutton.config(text="A la fin du minuteur ({} min)".format(e))
		
	def help(self):
		if self.fenHelp:
			self.fenHelp.destroy()
			
		self.master.field.ps = True
		root = Toplevel(self)
		self.fenHelp = root
		root.title("Snakes | Aide")
		root.resizable(width=False, height=False)
		Message(root, text="Guider votre serpent avec les touches de directions de votre clavier.\n\n<Up> pour la direction de haut\n<Down> pour la direction du bas\n<Left> pour la direction de gauche\n<Right> pour la direction de droite").pack()
		root.mainloop()
		
	def instructions(self):
		if self.fenInstructions:
			self.fenInstructions.destroy()
			
		self.master.field.ps = True
		root = Toplevel(self)
		self.fenInstructions = root
		root.title("Snakes | Instructions")
		root.resizable(width=False, height=False)
		Message(root, text="Vous devez relever le défis contre un serpent gourmand dans une cage. Le jeu consiste à guider votre serpent pour qu'il mange autant d'éléments possible que Red-snake afin de pouvoir gagner la partie.").pack()
		root.mainloop()
		
	def defineGover(self):
		if self.gameoverVar.get() == "num":
			self.numScale.config(state=NORMAL)
			self.minScale.config(state=DISABLED)
		else:
			self.minScale.config(state=NORMAL)
			self.numScale.config(state=DISABLED)
		
	def valid(self):
		depl = self.deplVar.get()
		min_ = self.minVar.get()
		num = self.numVar.get()
		grow = self.growVar.get()
		g_over = self.gameoverVar.get()

		self.master.depl, self.master.grow, self.master.min = depl, grow, min_
		self.master.num, self.master.g_over = num, g_over
		Field = self.master.field
		Niveauscore = self.master.niveauscore
		value = min_
		if g_over == "num":
			value = num
			Niveauscore.minnumLabel.config(text="Maxi score - {}".format(num))
		elif g_over == "min":
			Niveauscore.minnumLabel.config(text="Minuteur - 0{}:00".format(min_))
			
		Field.data["config"]["depl"] = depl
		Field.data["config"]["grow"] = grow
		Field.data["config"]["game_over"]["value"] = g_over
		Field.data["config"]["game_over"][g_over] = value
		
		self.master.field.saveData()
		if depl:
			self.master.bind("<Left>", Field.directionLeft)
			self.master.bind("<Right>", Field.directionRight)
			self.master.bind("<Up>", Field.directionTop)
			self.master.bind("<Down>", Field.directionBottom)
		else:
			self.master.bind("<Left>", Field.left)
			self.master.bind("<Right>", Field.right)
			self.master.bind("<Up>", Field.top)
			self.master.bind("<Down>", Field.bottom)
			
		if Field.isPlaying:
			self.master.options.newPart()
			
		self.fenConfig.destroy()
		
class Niveauscore(Frame):
	def __init__(self, boss):
		Frame.__init__(self)
		
		self.niveauLabel = Label(self, text="Niveau > Facile", anchor=NW)
		self.scoreLabel = Label(self, text="Score > 0000")
		self.minnumLabel = Label(self, text="Minuteur - 01:00")
		can = Canvas(self, width=100, height=20)
		
		for ij in range(0,6):
			c = "orange"
			if not ij:
				c = "red"
			can.create_rectangle(ij*20, 0, (ij+1)*20, 20, fill=c, outline="black")
		self.redsnakescoreLabel = Label(self, text="0000")
			
		self.niveauLabel.pack(side=LEFT, padx=5)
		self.scoreLabel.pack(side=LEFT, padx=5)
		self.minnumLabel.pack(side=LEFT, padx=5)
		self.redsnakescoreLabel.pack(side=BOTTOM)
		can.pack(side=RIGHT, padx=10, pady=5)
		
class Field(Frame):
	def __init__(self, boss):
		Frame.__init__(self)

		self.data = {"score": {"snake_1": {0:[-1, -1, -1, -1, -1], 1:[-1, -1, -1, -1, -1], 2:[-1, -1, -1, -1, -1]}, "snake_2": {0:[-1, -1, -1, -1, -1], 1:[-1, -1, -1, -1, -1], 2:[-1, -1, -1, -1, -1]}}, "level":0, "config": {"depl": 0, "grow": 0, "game_over": { "value": "min", "min":1, "num": 0}}}
		self.red_snake_after, self.snake_after = None, None
	
		self.can = Canvas(self, width=400, height=400, bg="white", relief=SOLID, bd=1)
		self.can.pack(side=LEFT)
		self.startButton = Button(self, text="Démarrer", bg="light green", command=self.start)
		self.startButton.pack(padx=5, pady=5)

		self.initialization()
		
	def initialization(self):
		self.isPlaying = False
		self.init, self.ps = False, False
		self.count = 0
		self.gameover = False
		self.score, self.red_score = 0, 0
		self.len, self.eat = 20, False
		self.serp = [208, 209, 210, 211, 212]
		self.red_serp = [25, 24, 23, 22, 21]
		self.items, self.red_items= [0]*400, [0]*400
		self.direction = "L"
		
		self.wall = []
		self.pos = 0
		
		for i in range(0, 400):
			self.wall.append(i)
		
		self.ll = []
		self.mouse = [0]*400
	
	def start(self):
		w, h = int(self.can.cget("width")), int(self.can.cget("height"))
		c, ij = w/20, 0
		for i in range(0, 20):
			for j in range(0, 20):
				_fill, _red_fill = "", ""
				_outline, _red_outline = "", ""
				if self.init:
					self.can.itemconfigure(self.items[ij], fill="white", outline="white")
					
					if self.red_serp.__contains__(ij):
						_red_fill, _red_outline = "orange", "black"
						if self.wall.__contains__(ij):
							self.wall.remove(ij)
					if self.red_serp[0] == ij:
						_red_fill, _red_outline = "red", "black"
						
					if self.serp.__contains__(ij):
						_fill, _outline = "light green", "black"
						if self.wall.__contains__(ij):
							self.wall.remove(ij)
					if self.serp[0] == ij:
						_fill, _outline = "green", "black"
						
				if ij < 20 or not ij%20 or ij%20 == 19 or ij > 380:
					_fill = "grey"
					_outline="black"
					if self.wall.__contains__(ij):
						self.wall.remove(ij)
				self.items[ij] = self.can.create_rectangle(j*c, i*c, (j+1)*c, (i+1)*c, outline=_outline, fill=_fill)
				self.red_items[ij] = self.can.create_rectangle(j*c, i*c, (j+1)*c, (i+1)*c, outline=_red_outline, fill=_red_fill)	
				if self.init:
					self.mouse[ij] = self.can.create_oval(j*c, i*c, (j+1)*c, (i+1)*c, fill="", outline="")
				ij += 1
		if not self.init:
			self.ps = True
			self.startButton.configure(state=DISABLED)
			self.master.options.opt1.config(state=DISABLED)
			c = ["light green", "orange", "light blue"]
			aa = [131, 150, 151, 169, 171, 188, 191, 211, 231, 251]
			bb = [148, 149, 150, 151, 171, 190, 209, 228, 231, 248, 249, 250, 251]
			cc = [128, 129, 130, 131, 151, 171, 189, 190, 211, 231, 248, 249, 250, 251]
			if not self.count:
				self.ll = aa
			elif self.count == 1:
				for a in aa:
					self.can.itemconfigure(self.items[a], fill="white", outline="white")
				self.ll = bb
			elif self.count == 2:
				for b in bb:
					self.can.itemconfigure(self.items[b], fill="white", outline="white")
				self.ll = cc
			for e in range(0, 400):
				if self.ll.__contains__(e):
					self.can.itemconfig(self.items[e], outline="black", fill=c[self.count])
			if 2 > self.count:
				self.count += 1
			else:
				self.init = True
				
			self.can.after(1000, self.start)
		else:
			self.ps, self.isPlaying = False, True
			self.dec_min = self.master.min*60
			self.dec_num = self.master.num
			self.grow = self.master.grow
			self.depl = self.master.depl
			self.g_over = self.master.g_over
			self.startButton.configure(text=">> Pause", bg="light blue", state=NORMAL, command=self.pause)
			self.master.options.opt1.config(state=NORMAL)
			self.meat()
			self.driveRedSnake()
			if self.g_over == "min":
				self.decompteur()
			if self.depl:
				self.autoSnake()
					
	def saveData(self):
		self.master.initialization()
		
	def autoSnake(self):
		if self.direction == "L":
			self.left(None)
		elif self.direction == "R":
			self.right(None)
		elif self.direction == "T":
			self.top(None)
		elif self.direction == "B":
			self.bottom(None)
			
	def driveRedSnake(self):
		e0 = self.red_serp[0]
		e1 = self.red_serp[1]
		x, y = self.pos%20, int(self.pos/20)
		if e0%20 > x and int(e0/20) > y:
			#print("Haut-Gauche")
			if (e0-20) != e1:
				self.goTop(self.red_serp, self.red_items)
			elif (e0-1) != e1:
				self.goLeft(self.red_serp, self.red_items)
				
		elif e0%20 > x and int(e0/20)<y:
			#print("Bas-Gauche")
			if (e0+20) != e1:
				self.goBottom(self.red_serp, self.red_items)
			elif (e0-1) != e1:
				self.goLeft(self.red_serp, self.red_items)
				
		elif e0%20 < x and int(e0/20) > y:
			#print("Haut-Droite")
			if (e0-20) != e1:
				self.goTop(self.red_serp, self.red_items)
			elif (e0+1) != e1:
				self.goRight(self.red_serp, self.red_items)
				
		elif e0%20 < x and int(e0/20) < y:
			#print("Bas-Droite")
			if (e0+20) != e1:
				self.goBottom(self.red_serp, self.red_items)
			elif (e0+1) != e1:
				self.goRight(self.red_serp, self.red_items)
				
		elif e0%20 == x:
			#print("Haut-bas")
			if (e0-20) != e1 and int(e0/20) > y:
				self.goTop(self.red_serp, self.red_items)			
			elif (e0+20) != e1 and int(e0/20) < y:
				self.goBottom(self.red_serp, self.red_items)
				
			elif (e0+20) == e1 and int(e0/20) < y or (e0-20) == e1 and int(e0/20) > y:
				if e0%20 == 1:
					self.goRight(self.red_serp, self.red_items)
				else:
					self.goLeft(self.red_serp, self.red_items)
			
		elif int(e0/20) == y:
			#print("Gauche-Droite")
			if (e0-1) != e1 and (e0%20) > x:
				self.goLeft(self.red_serp, self.red_items)
			elif (e0+1) != e1 and (e0%20) < x:
				self.goRight(self.red_serp, self.red_items)
				
			elif (e0-1) == e1 and (e0%20) > x or (e0+1) == e1 and (e0%20) < x:
				if int(e0/20) == 1:
					self.goBottom(self.red_serp, self.red_items)
				else:
					self.goTop(self.red_serp, self.red_items)
	
	def top(self, e):
		if self.init:
			self.goTop(self.serp, self.items)
	
	def bottom(self, e):
		if self.init:
			self.goBottom(self.serp, self.items)
		
	def left(self, e):
		if self.init:
			self.goLeft(self.serp, self.items)

	def right(self, e):
		if self.init:
			self.goRight(self.serp, self.items)
		
	def goBottom(self, snake, items):
		e = snake[0]
		if snake == self.serp:
			self.direction = "B"
		if e:
			self.move(e+20, snake, items)
		
	def goTop(self, snake, items):
		e = snake[0]
		if snake == self.serp:
			self.direction = "T"
		if e:
			self.move(e-20, snake, items)
					
	def goRight(self, snake, items):
		e = snake[0]
		if snake == self.serp:
			self.direction = "R"
		if e:
			self.move(e+1, snake, items)
			
	def goLeft(self, snake, items):
		e = snake[0]
		if snake == self.serp:
			self.direction = "L"
		if e:
			self.move(e-1, snake, items)
	
	def directionBottom(self, e):
		self.direction = "B"
		
	def directionTop(self, e):
		self.direction = "T"
		
	def directionLeft(self, e):
		self.direction = "L"
		
	def directionRight(self, e):
		self.direction = "R"
		
	def decompteur(self):	
		Niveauscore = self.master.niveauscore
		Niveauscore.minnumLabel.config(text="Minuteur - {}".format(self.convertisseur(self.dec_min, "min")))
		if not self.gameover and not self.ps and self.master.g_over == "min" and self.dec_min:
			self.dec_min -= 1
			if not self.dec_min:
				Niveauscore.minnumLabel.config(text="Minuteur - 00:00")
			else:
				self.can.after(1000, self.decompteur)
		
	def convertisseur(self, value, type_):
		cc = ""
		if type_ == "min":
			m = int(value/60)
			s = value - 60*m
			cc = "0{}:{}".format(m, s)
			if 10 > s:
				cc = "0{}:0{}".format(m, s)
		else:
			if 10 > value and value >= 0:
				cc = "000{}".format(value)
			elif 100 > value and value >= 10:
				cc = "00{}".format(value)
			elif 1000 > value and value >= 100:
				cc = "0{}".format(value)
			else:
				cc = str(value)
		return cc
		
	def pause(self):
		if not self.gameover:
			self.dec_min = self.master.min*60
			self.dec_num = self.master.num
			self.grow = self.master.grow
			self.depl = self.master.depl
			self.g_over = self.master.g_over
			if not self.ps:
				self.ps = True
				self.startButton.configure(text="Continue")
				if self.red_snake_after:
					self.can.after_cancel(self.red_snake_after)
				if self.snake_after:
					self.can.after_cancel(self.snake_after)
			else:
				self.ps = False
				self.startButton.configure(text=">> Pause")
				self.driveRedSnake()
				if self.depl:
					self.autoSnake()
		else:
			self.master.options.newPart

	def move(self, value, snake, items):
		e = snake[0]
		l = snake[len(snake)-1]
			
		if value != snake[1] and not self.ps:
			self.can.itemconfigure(items[l], outline="", fill="")
			snake.insert(0, value)
				
			dec_num = self.master.num
			if (not value%20 or value%20 == 19 or not int(value/20) or int(value/20) == 19) and snake == self.serp or self.master.g_over == "num" and (self.score == dec_num or self.red_score == dec_num) or (self.master.g_over == "min" and not self.dec_min):
				
				self.ps = True
				level = self.data["level"]
				snake_1, snake_2 = self.data["score"]["snake_1"], self.data["score"]["snake_2"]
				if len(snake_1[level]) == 5:
					snake_1[level].pop(4)
	
				if len(snake_2[level]) == 5:
					snake_2[level].pop(4)
					
				snake_1[level].insert(0, self.score)
				snake_2[level].insert(0, self.red_score)
				self.isPlaying = False
				self.gameover = True
				txt = "GAME OVER"
				if self.master.g_over == "num" and (self.score == dec_num or self.red_score == dec_num):
					txt = "MAXIMUM ATTEINT"
				elif self.master.g_over == "min" and not self.dec_min:
					txt = "TEMPS ÉCOULÉ"
				self.can.create_text(200, 200, text=txt, font="Arial 15 bold", fill="red")
				self.saveData()
				
			if value == self.pos:
				self.eat = True
				if snake == self.serp:
					self.score += 1
					self.master.niveauscore.scoreLabel.config(text="Score > {}".format(self.convertisseur(self.score, None)))
				else:
					self.red_score += 1
					self.master.niveauscore.redsnakescoreLabel.config(text=str(self.convertisseur(self.red_score, None)))
					
				if not self.grow:
					snake.pop(len(snake)-1)
					self.wall.append(snake[len(snake)-1])
					
				self.meat()
				
			else:
				snake.pop(len(snake)-1)
				self.wall.append(snake[len(snake)-1])
			
			if self.wall.__contains__(value):
				self.wall.remove(value)
			if snake == self.serp:
				body, head = "light green", "green"
			else:
				body, head = "orange", "red"
			for s in snake:
				self.can.itemconfigure(items[s], fill=body, outline="black")
			self.can.itemconfigure(items[value], fill=head)	
						
			if self.gameover:
				self.startButton.config(text="Réessayer", bg="light green", command=self.master.options.newPart)
							
			if snake == self.serp and self.depl:
				if self.snake_after:
					self.can.after_cancel(self.snake_after)
				self.snake_after = self.can.after(1000-300*(1+self.data["level"]), self.autoSnake)
			if snake == self.red_serp:
				if self.red_snake_after:
					self.can.after_cancel(self.red_snake_after)
				self.red_snake_after = self.can.after(1000-300*(1+self.data["level"]), self.driveRedSnake)
		elif value == snake[1] and snake == self.serp and self.depl:
			if self.direction == "R":
				self.direction = "L"
				
			elif self.direction == "L":
				self.direction = "R"
				
			elif self.direction == "T":
				self.direction = "B"
				
			elif self.direction == "B":
				self.direction = "T"
				
			self.autoSnake()
			
	def meat(self):
		self.can.itemconfigure(self.mouse[self.pos], fill="", outline="")
		m = randrange(0, len(self.wall))
		self.pos = self.wall[m]
		self.can.itemconfigure(self.mouse[self.pos], fill="yellow", outline="black")
			
class Game(Tk):
	def __init__(self):
		Tk.__init__(self)
		self.title("Snakes")
		self.minsize(550, 520)
		self.maxsize(550, 520)
		
		self.min, self.num, self.g_over = 1, 100, "min"
		self.niv, self.depl, self.grow = 0, 0, 0
		
		self.options = Options(self)
		self.niveauscore = Niveauscore(self)
		self.field = Field(self)
		
		self.options.pack(fill=X)
		self.niveauscore.pack(fill=X)
		self.field.pack(side=LEFT, padx=5, pady=5)

		self.bind("<Left>", self.field.left)
		self.bind("<Right>", self.field.right)
		self.bind("<Up>", self.field.top)
		self.bind("<Down>", self.field.bottom)
		
		try:
			niv = ["Facile", "Moyen", "Difficile"]
			with open("./snakes.data", "rb") as fic:
				data = pickle.Unpickler(fic).load()
				if data:
					config = data["config"]
					self.niv = data["level"]
					self.depl = config["depl"]
					self.grow = config["grow"]
					self.g_over = config["game_over"]["value"]
					self.min = config["game_over"]["min"]
					self.num = config["game_over"]["num"]
					
					self.options.niveau.set(self.niv)
					self.options.deplVar.set(self.depl)
					self.options.growVar.set(self.grow)
					self.options.minVar.set(self.min)
					self.options.numVar.set(self.num)
					self.options.gameoverVar.set(self.g_over)
					
					self.niveauscore.niveauLabel.config(text="Niveau > {}".format(niv[self.niv]))
					if self.g_over == "min":
						self.niveauscore.minnumLabel.config(text="Minuteur - 0{}:00".format(self.min))
					else:
						self.niveauscore.minnumLabel.config(text="Maxi score - {}".format(self.num))
					
					self.field.data = data
		except:
			self.initialization()

	def initialization(self):
		with open("./snakes.data", "wb") as fic:
			pickle.Pickler(fic).dump(self.field.data)

if __name__=="__main__":
	Game().mainloop()