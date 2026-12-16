Client initialization is pure. Existing consumers call New and Tenant.
Add NewClient(tenant string, opts ...Option) (*Client, error) for non-empty tenant names.
Default timeout 50 ms and retry delay 10 ms. WithTimeoutMS(int) and WithDelayMS(int) are independent settings.
Require 0 < delay < timeout. Settings() (int,int) returns timeout then delay in milliseconds.
WithWriter supplies an optional I/O capability to Archive(ctx context.Context, id string) (string,error).
The delegate takes the same arguments and results. Call it once, forwarding both arguments unchanged. Construction errors match ErrInvalid. Unsupported operations match ErrUnsupported.
