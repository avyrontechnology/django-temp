import uuid

from django_celery_beat.models import ClockedSchedule, PeriodicTask
from fmgeadda_log.log import Log

from fmgeadda.exception import TaskSchedulerException

logger = Log().get_default_logger()

"""
    create task like below:
    from task.scheduler import TaskScheduler
    from django.utils import timezone
    from datetime import timedelta
    time = timezone.now() + timedelta(minutes=1)
    task = "notification.tasks.send_async_otp"
    args = '["+918999369649", "Account Verification! Your OTP for Medway is 656670. It expires in 10 minutes", "656670", true, true]'
    TaskScheduler.create_clocked_task(time, task, args)

"""


class TaskScheduler:
    @staticmethod
    def create_clocked_task(time, task_name, args):
        """Will create clocked task.

        Args:
            time (_type_): when you want to execute the task.
            task_name (_type_): task method name. i.e notification.tasks.send_async_otp
            args (_type_): args required for that task.
        """
        try:
            schedule = ClockedSchedule.objects.create(clocked_time=time)
            unique_name = f"{task_name}:{time}:{uuid.uuid4().hex[:8]}"  # Generate an 8-character hexadecimal identifier
            task = PeriodicTask.objects.create(
                name=unique_name,
                task=task_name,
                clocked=schedule,
                one_off=True,
                args=args,
            )
            task.save()
            logger.info(
                "Clocked task created. task_id: %s, task_name: %s, args: %s"
                % (task.id, task_name, args)
            )
        except Exception as ex:
            logger.error(
                "Exception occured while creating clocked task. task_name: %s, args: %s, Ex: %s"
                % (task_name, args, str(ex))
            )
            raise TaskSchedulerException(
                "Exception occured while creating clocked task."
            )
