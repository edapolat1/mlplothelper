from concurrent.futures import ThreadPoolExecutor
from threading import Lock


class ParallelPlotRunner:
    """
    Runs multiple plot jobs in parallel using ThreadPoolExecutor.
    """

    _plot_lock = Lock()

    @staticmethod
    def run_jobs(jobs):
        """
        Runs plot jobs using threads.

        Each job should be a dictionary with:
        - plotter
        - args
        - kwargs
        """

        results = []

        # Helper function for running one plot job
        def run_one_job(job):

            plotter = job["plotter"]
            args = job.get("args", [])
            kwargs = job.get("kwargs", {})

            # Matplotlib can have problems if many plots are drawn at the same time.
            # Lock is used to prevent empty plots.
            with ParallelPlotRunner._plot_lock:
                return plotter.plot(*args, **kwargs)

        # Run jobs with ThreadPoolExecutor
        with ThreadPoolExecutor() as executor:

            futures = [
                executor.submit(run_one_job, job)
                for job in jobs
            ]

            for future in futures:
                results.append(future.result())

        return results