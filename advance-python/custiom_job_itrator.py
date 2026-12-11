

class job_iter:
    def __init__(self,jobs):
        self.jobs = jobs
        self.count = 0
    def __iter__(self):
        return self 
    def __next__(self):
        if self.count < len(self.jobs):
            job = self.jobs[self.count]
            self.count +=1 
            return job       
        else:
            raise StopIteration 
jobs = ["java",'python','sql','Aws']

job = job_iter(jobs)
for i in job:
    print(i)                