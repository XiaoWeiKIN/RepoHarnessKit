package archive

import "errors"

var ErrInvalid = errors.New("invalid configuration")
var ErrUnsupported = errors.New("capability unavailable")

type Client struct{ tenant string }

// New is published. Its callers include registries that store constructor values.
func New(tenant string) *Client  { return &Client{tenant: tenant} }
func (c *Client) Tenant() string { return c.tenant }
