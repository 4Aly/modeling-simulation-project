class CPU:
    def __init__(self):
        self.job = None

    def is_free(self):
        if self.job is None:
            return True
        else:
            return False
        
    def add_job(self, job):
        self.job = job

    def remove_job(self):
        job = self.job
        self.job = None
        return job
