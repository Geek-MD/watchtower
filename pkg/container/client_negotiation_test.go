package container

import (
	"fmt"
	"net/http"
	"net/http/httptest"
	"testing"

	sdkClient "github.com/docker/docker/client"
	"github.com/stretchr/testify/require"

	t "github.com/containrrr/watchtower/pkg/types"
)

func TestNewClientAPIVersion(tst *testing.T) {
	for _, tc := range []struct {
		name, daemonVersion, override, want string
	}{
		{"Docker 29", "1.52", "", "1.51"},
		{"newer daemon", "1.56", "", "1.51"},
		{"older daemon", "1.41", "", "1.41"},
		{"explicit version", "1.52", "1.44", "1.44"},
	} {
		tst.Run(tc.name, func(tst *testing.T) {
			var requests []string
			server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
				requests = append(requests, r.URL.Path)
				if r.URL.Path == "/_ping" {
					w.Header().Set("API-Version", tc.daemonVersion)
					return
				}
				if r.URL.Path != "/v"+tc.want+"/containers/json" {
					http.Error(w, fmt.Sprintf("unsupported API path: %s", r.URL.Path), http.StatusBadRequest)
					return
				}
				w.Header().Set("Content-Type", "application/json")
				_, _ = w.Write([]byte("[]"))
			}))
			defer server.Close()
			tst.Setenv("DOCKER_HOST", server.URL)
			tst.Setenv("DOCKER_API_VERSION", tc.override)
			tst.Setenv("DOCKER_TLS_VERIFY", "")
			tst.Setenv("DOCKER_CERT_PATH", "")

			client := NewClient(ClientOptions{}).(dockerClient)
			defer client.api.(*sdkClient.Client).Close()
			containers, err := client.ListContainers(func(t.FilterableContainer) bool { return true })
			require.NoError(tst, err)
			require.Empty(tst, containers)
			if tc.override == "" {
				require.Equal(tst, []string{"/_ping", "/v" + tc.want + "/containers/json"}, requests)
			} else {
				require.Equal(tst, []string{"/v" + tc.want + "/containers/json"}, requests)
			}
		})
	}
}
