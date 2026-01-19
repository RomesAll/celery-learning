from celery import Celery

app = Celery('example', #имя текущего модуля, который будет исп. для хеширования
                    broker='amqp://guest:guest@localhost:5672//', #брокер от куда воркеры будут брать задачи
                    backend='rpc://', #бекенд куда будет отправляться результат
                      #(rpc:// - временное хранилище rmq)
                      #(redis://localhost:6379/0)
                      #(db+sqlite:///results.sqlite)
                    include=['celery_pr1.tasks'])   #для подключения задач, которые находятся в других файлах


# Для запуска воркеров celery: celery -A celery_pr1.celery_app worker --loglevel=INFO
# Рекомендуется использовать celery daemon
''' 
  celery worker --help
  Usage: celery worker [OPTIONS]
    $ celery --app=proj worker -l INFO
    $ celery -A proj worker -l INFO -Q hipri,lopri
    $ celery -A proj worker --concurrency=4   для кол-ва воркеров (не больше кол-ва ядер в процессоре)
    $ celery -A proj worker --concurrency=1000 -P eventlet
    $ celery worker --autoscale=10,0
 
  Worker Options:
    -n, --hostname HOSTNAME         Set custom hostname (e.g., 'w1@%%h').
                                    Expands: %%h (hostname), %%n (name) and %%d,
                                    (domain).
    -D, --detach                    Start worker as a background process.
    -S, --statedb PATH              Path to the state database. The extension
                                    '.db' may be appended to the filename.
    -l, --loglevel [DEBUG|INFO|WARNING|ERROR|CRITICAL|FATAL]
                                    Logging level.
    -O, --optimization [default|fair]
                                    Apply optimization profile.
    --prefetch-multiplier <prefetch multiplier>
                                    Set custom prefetch multiplier value for
                                    this worker instance.
    --disable-prefetch              Disable broker prefetching. The worker will
                                    only fetch a task when a process slot is
                                    available. Only supported with Redis
                                    brokers.
 
  Pool Options:
    -c, --concurrency <concurrency>
                                    Number of child processes processing the
                                    queue.  The default is the number of CPUs
                                    available on your system.
    -P, --pool [prefork|eventlet|gevent|solo|processes|threads|custom]
                                    Pool implementation.
    -E, --task-events, --events     Send task-related events that can be
                                    captured by monitors like celery events,
                                    celerymon, and others.
    --time-limit FLOAT              Enables a hard time limit (in seconds
                                    int/float) for tasks.
    --soft-time-limit FLOAT         Enables a soft time limit (in seconds
                                    int/float) for tasks.
    --max-tasks-per-child INTEGER   Maximum number of tasks a pool worker can
                                    execute before it's terminated and replaced
                                    by a new worker.
    --max-memory-per-child INTEGER  Maximum amount of resident memory, in KiB,
                                    that may be consumed by a child process
                                    before it will be replaced by a new one.  If
                                    a single task causes a child process to
                                    exceed this limit, the task will be
                                    completed and the child process will be
                                    replaced afterwards. Default: no limit.
'''

